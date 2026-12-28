// Google sign-in and per-user cloud sync of progress (Firebase Auth + Firestore).
// Loaded as an ES module after app.js. Does nothing, and shows no sign-in button, until
// firebase-config.js holds a real config. localStorage stays the working copy; when signed in,
// it is merged with users/{uid}/progress/* and every change is written back (debounced).
const SDK = "https://www.gstatic.com/firebasejs/13.5.1/";
const cfg = window.FIREBASE_CONFIG || {};
const configured = typeof cfg.apiKey === "string" && typeof cfg.projectId === "string" &&
  !/REPLACE|PASTE|YOUR_/i.test(cfg.apiKey + cfg.projectId + (cfg.appId || ""));
const App = window.RevisionApp, P = window.Progress;
const $acct = document.getElementById("account"), $foot = document.getElementById("foot");
const footSignedOut = $foot ? $foot.innerHTML : "";
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

if (configured && App && P && $acct) start().catch(err => { console.warn("Sign-in unavailable:", err); $acct.hidden = true; });

async function start() {
  const [{ initializeApp }, A, F] = await Promise.all(["firebase-app.js", "firebase-auth.js", "firebase-firestore.js"].map(f => import(SDK + f)));
  const fb = initializeApp(cfg);
  const auth = A.getAuth(fb);
  // Memory cache only: localStorage already keeps progress across reloads and offline, and nothing
  // of a signed-out account is left in IndexedDB. Writes made offline are queued until reconnected.
  const db = F.initializeFirestore(fb, { localCache: F.memoryLocalCache(), ignoreUndefinedProperties: true });
  const provider = new A.GoogleAuthProvider();
  provider.setCustomParameters({ prompt: "select_account" });

  let user = null, unsub = null, ready = false, timer = null, pending = 0, failed = false, note = "";
  let cloud = {}, snapCloud = {}, lastSig = null;
  const progressRef = id => F.doc(db, "users", user.uid, "progress", id);
  // What gets compared and stored: no in-progress session, no local owner tag, no save time.
  const clean = s => { const c = Object.assign({}, s); delete c.current; delete c.owner; return c; };
  const sig = s => { const c = clean(s); delete c.saved; return P.stable(c); };

  function render() {
    $acct.hidden = false;
    if (!user) {
      $acct.innerHTML = `<button type="button" class="acct-btn" data-acct="in"><span class="long">Sign in with Google</span><span class="short">Sign in</span></button>` +
        (note ? `<span class="acct-note">${esc(note)}</span>` : "");
      if ($foot) $foot.innerHTML = footSignedOut + " Sign in with Google to keep your progress in your account and use it on other devices. If you sign in, your data may be viewed by the site owner and used to improve the app.";
      return;
    }
    const state = failed ? "error" : pending || timer || !ready ? (navigator.onLine ? "busy" : "offline") : "ok";
    const label = { ok: "Synced to your account", busy: "Saving to your account…", offline: "Offline: changes will sync when you reconnect", error: "Couldn't sync. Progress is still saved in this browser." }[state];
    const name = (user.displayName || user.email || "Signed in").split(" ")[0];
    $acct.innerHTML = `<span class="acct-dot ${state}" title="${esc(label)}" role="img" aria-label="${esc(label)}"></span>` +
      `<span class="acct-name" title="${esc(user.email || "")}">${esc(name)}</span>` +
      `<button type="button" class="acct-btn quiet" data-acct="out">Sign out</button>`;
    if ($foot) $foot.innerHTML = `Signed in as <b>${esc(user.email || name)}</b>. Progress is saved in this browser and synced to your account, so it follows you to other devices. Your data may be viewed by the site owner and used to improve the app. ${state === "ok" ? "" : esc(label) + "."}`;
  }

  $acct.addEventListener("click", async e => {
    const b = e.target.closest("[data-acct]"); if (!b) return;
    if (b.dataset.acct === "in") {
      note = "";
      // Popup first (it must start straight from the tap); redirect where popups can't open,
      // e.g. a home-screen web app on iOS or a blocked popup.
      if (navigator.standalone) return A.signInWithRedirect(auth, provider);
      try { await A.signInWithPopup(auth, provider); }
      catch (err) {
        if (["auth/popup-blocked", "auth/operation-not-supported-in-environment", "auth/web-storage-unsupported"].includes(err.code)) return A.signInWithRedirect(auth, provider);
        if (!["auth/popup-closed-by-user", "auth/cancelled-popup-request", "auth/user-cancelled"].includes(err.code)) { note = "Sign-in failed. Please try again."; console.warn(err); render(); }
      }
    } else {
      clearTimeout(timer); timer = null; push();
      if (pending && !confirm("Some progress hasn't reached your account yet (you may be offline). Sign out anyway? It will be removed from this browser.")) return;
      A.signOut(auth);
    }
  });

  A.getRedirectResult(auth).catch(err => { note = "Sign-in failed. Please try again."; console.warn(err); render(); });
  addEventListener("online", () => { if (user) { push(); render(); } });
  addEventListener("offline", () => { if (user) render(); });

  A.onAuthStateChanged(auth, u => {
    if (u && (!user || user.uid !== u.uid)) begin(u);
    else if (!u && user) end();
    render();
  });

  function begin(u) {
    if (unsub) unsub();
    user = u; ready = false; failed = false; cloud = {}; snapCloud = {};
    App.signedIn = true;
    const s = App.state();
    // A copy left by a different account is not mixed into this one; an unowned copy is.
    const mine = s.owner && s.owner !== u.uid ? P.blank() : P.normalize(s);
    mine.owner = u.uid;
    App.replace(mine);
    lastSig = sig(App.state());
    App.onSave = schedule;
    profile(u);
    checkAdmin(u);
    unsub = F.onSnapshot(F.collection(db, "users", u.uid, "progress"), { includeMetadataChanges: true }, snap => {
      if (snap.metadata.hasPendingWrites || snap.metadata.fromCache) return;
      snapCloud = {}; snap.forEach(d => { snapCloud[d.id] = d.data(); });
      cloud = Object.assign({}, snapCloud);
      const local = App.state();
      const merged = P.merge(local, P.fromChunks(snapCloud));
      merged.owner = u.uid;
      if (sig(merged) !== sig(local) || merged.saved !== local.saved) App.replace(merged);
      lastSig = sig(App.state());
      ready = true; failed = false;
      push(); render();
    }, err => { console.warn("Sync error:", err); failed = true; render(); });
  }

  function end() {
    if (unsub) unsub(); unsub = null;
    clearTimeout(timer); timer = null;
    user = null; ready = false; pending = 0; failed = false;
    App.signedIn = false; App.onSave = null;
    if (App.setAdmin) App.setAdmin(null);
    // Signed out: this browser goes back to a blank, local-only copy. The progress stays in the account.
    App.replace(P.blank());
  }

  function schedule() {
    clearTimeout(timer);
    timer = setTimeout(() => { timer = null; push(); render(); }, 2000);
  }

  function push() {
    if (!user || !ready) return;
    const s = App.state();
    const now = sig(s);
    if (lastSig !== null && now !== lastSig) App.touch(); // changed here: this copy is now the newer one for settings
    lastSig = now;
    const want = P.toChunks(clean(App.state()));
    const batch = F.writeBatch(db);
    let n = 0;
    for (const [id, data] of Object.entries(want)) {
      if (!cloud[id] || P.stable(cloud[id]) !== P.stable(data)) { batch.set(progressRef(id), data); n++; }
    }
    for (const id of Object.keys(cloud)) if (!want[id]) { batch.delete(progressRef(id)); n++; }
    if (!n) return;
    cloud = want;
    pending++; render();
    const uid = user.uid;
    batch.commit().then(() => { if (user && user.uid === uid) { pending--; render(); } })
      .catch(err => {
        console.warn("Sync write failed:", err);
        if (user && user.uid === uid) { pending--; failed = true; cloud = Object.assign({}, snapCloud); lastSig = null; render(); }
      });
  }

  // Admins are listed in admins/{uid}, added by hand in the Firebase console. The rules let an admin
  // read (never write) every users/{uid} and its progress; everyone else gets nothing.
  async function checkAdmin(u) {
    try {
      const d = await F.getDoc(F.doc(db, "admins", u.uid));
      if (!d.exists() || !user || user.uid !== u.uid || !App.setAdmin) return;
      App.setAdmin({
        async load() {
          const users = await F.getDocs(F.collection(db, "users"));
          return Promise.all(users.docs.map(async d => {
            const chunks = {};
            (await F.getDocs(F.collection(db, "users", d.id, "progress"))).forEach(c => { chunks[c.id] = c.data(); });
            const p = d.data(), ms = t => t && t.toMillis ? t.toMillis() : null;
            return { uid: d.id, profile: { displayName: p.displayName || null, email: p.email || null, createdAt: ms(p.createdAt), lastSeen: ms(p.lastSeen) }, progress: P.fromChunks(chunks) };
          }));
        },
      });
    } catch (err) { /* not an admin, or offline */ }
  }

  // A small profile beside the progress, for later per-user features.
  async function profile(u) {
    const ref = F.doc(db, "users", u.uid);
    const data = { displayName: u.displayName || null, email: u.email || null, lastSeen: F.serverTimestamp() };
    try {
      const d = await F.getDoc(ref);
      if (!d.exists() || !d.get("createdAt")) data.createdAt = F.serverTimestamp();
      await F.setDoc(ref, data, { merge: true });
    } catch (err) { /* offline or not yet allowed: retried on the next visit */ }
  }

  render();
}
