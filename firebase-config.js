// Firebase web config for Google sign-in and cloud sync.
// Paste the values from Firebase console > Project settings > General > Your apps > Web app > SDK setup
// and configuration ("Config"). While these are placeholders the app runs signed-out only, with no
// sign-in button. These values are not secret: access is controlled by firestore.rules.
window.FIREBASE_CONFIG = {
  apiKey: "REPLACE_ME",
  authDomain: "REPLACE_ME.firebaseapp.com",
  projectId: "REPLACE_ME",
  storageBucket: "REPLACE_ME.firebasestorage.app",
  messagingSenderId: "REPLACE_ME",
  appId: "REPLACE_ME",
};
