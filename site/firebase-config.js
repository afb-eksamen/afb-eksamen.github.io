/* Firebase-oppsett for brukerkontoer.
   Lim inn konfigurasjonen fra Firebase-konsollen (Prosjektinnstillinger → Dine apper → Web-app → SDK-oppsett).
   Disse verdiene er ikke hemmelige; tilgangen styres av sikkerhetsreglene i Firestore.
   Står den som null, virker siden som før uten innlogging. */
window.FIREBASE_CONFIG = null;
/* Eksempel:
window.FIREBASE_CONFIG = {
  apiKey: "AIza...",
  authDomain: "afb-eksamen.firebaseapp.com",
  projectId: "afb-eksamen",
  storageBucket: "afb-eksamen.appspot.com",
  messagingSenderId: "1234567890",
  appId: "1:1234567890:web:abc123"
};
*/
