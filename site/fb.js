/* Brukerkontoer med Firebase: innlogging (e-post/passord eller Google) og lagring i Firestore.
   Lagrer per bruker: hvilke kort man kan, stjerner, egne og redigerte kort, og hvor man slapp (fane, kapittel, kort, eksamen, oppgave). */
(function(){
const CFG=window.FIREBASE_CONFIG;
if(!CFG||!CFG.apiKey)return;
const V='10.12.2',BASE=`https://www.gstatic.com/firebasejs/${V}/`;
const H=()=>window.AFBHOOK;
const FB=window.FB={user:null,ready:false,open:()=>openAuth(),queue:()=>{},putCard:async()=>{},delCard:async()=>{}};
const btn=document.getElementById('acctBtn');
const ERR={'auth/invalid-email':'Ugyldig e-postadresse.','auth/missing-password':'Skriv inn et passord.','auth/weak-password':'Passordet må ha minst 6 tegn.',
 'auth/email-already-in-use':'Det finnes allerede en bruker med denne e-posten. Logg inn i stedet.','auth/invalid-credential':'Feil e-post eller passord.',
 'auth/wrong-password':'Feil e-post eller passord.','auth/user-not-found':'Fant ingen bruker med denne e-posten.','auth/too-many-requests':'For mange forsøk. Vent litt og prøv igjen.',
 'auth/popup-closed-by-user':'Innloggingen ble avbrutt.','auth/popup-blocked':'Nettleseren stoppet innloggingsvinduet. Tillat popup-vinduer for siden og prøv igjen, eller logg inn med e-post.','auth/cancelled-popup-request':'Innloggingsvinduet ble lukket. Trykk én gang til på «Fortsett med Google».','auth/unauthorized-domain':'Denne nettadressen er ikke godkjent i Firebase (Authentication → Settings → Authorized domains).',
 'auth/network-request-failed':'Ingen nettverkstilkobling.'};
const msg=e=>ERR[e&&e.code]||('Noe gikk galt'+(e&&e.code?` (${e.code})`:'')+'. Prøv igjen.');

let A,F,auth,db,unsubCards=null,saveT=null,lastSaved='';
(async()=>{try{
 const [app,au,fs]=await Promise.all([import(BASE+'firebase-app.js'),import(BASE+'firebase-auth.js'),import(BASE+'firebase-firestore.js')]);
 A=au;F=fs;const fbApp=app.initializeApp(CFG);auth=au.getAuth(fbApp);auth.languageCode='no';db=fs.getFirestore(fbApp);
 FB.ready=true;if(btn){btn.onclick=()=>FB.user?openAccount():openAuth()}setTimeout(()=>{if(btn)btn.hidden=false},4000);
 au.onAuthStateChanged(auth,u=>onUser(u));
}catch(e){console.warn('Firebase kunne ikke lastes',e)}})();

/* Tilbakemeldinger: alle kan sende (anonymt), bare eieren kan lese */
const OWNER='josefinegjertsen@gmail.com';
FB.sendFeedback=async(stars,text,name)=>{const d={stars:stars,text:String(text||'').slice(0,1500),t:F.serverTimestamp()};const nm=String(name||'').trim().slice(0,60);if(nm)d.name=nm;if(FB.user)d.uid=FB.user.uid;let r;try{r=await F.addDoc(F.collection(db,'feedback'),d)}catch(e){if(!d.uid)throw e;delete d.uid;r=await F.addDoc(F.collection(db,'feedback'),d)}try{const L=JSON.parse(localStorage.getItem('afb.myfb')||'[]');L.push(r.id);localStorage.setItem('afb.myfb',JSON.stringify(L.slice(-30)))}catch(e){}};
/* Svar fra eieren: vises for den som sendte tilbakemeldingen */
let fbReplyChecked='';
async function checkReplies(){if(!db)return;const who=(FB.user&&FB.user.uid)||'-';if(fbReplyChecked==who)return;fbReplyChecked=who;const got=new Map();
 let ids=[];try{ids=JSON.parse(localStorage.getItem('afb.myfb')||'[]')}catch(e){}
 await Promise.all(ids.map(async id=>{try{const x=await F.getDoc(F.doc(db,'feedback',id));if(x.exists())got.set(id,x.data())}catch(e){}}));
 if(FB.user){try{const qs=await F.getDocs(F.query(F.collection(db,'feedback'),F.where('uid','==',FB.user.uid)));qs.docs.forEach(x=>got.set(x.id,x.data()))}catch(e){}}
 let seen={};try{seen=JSON.parse(localStorage.getItem('afb.fbseen')||'{}')}catch(e){}
 const nyt=[...got.entries()].filter(([id,x])=>x.reply&&seen[id]!==x.reply);if(!nyt.length)return;
 const d=dlg(`<form method="dialog"><h2>Svar på tilbakemeldingen din</h2>${nyt.map(([id,x])=>`<div class="fbreply">${x.text?`<p class="small">Du skrev: «${esc(x.text)}»</p>`:''}<p>${esc(x.reply).replace(/\n/g,'<br>')}</p></div>`).join('')}<div class="edrow"><button class="btn pri" value="ok">Takk!</button></div></form>`);
 d.addEventListener('close',()=>{nyt.forEach(([id,x])=>seen[id]=x.reply);try{localStorage.setItem('afb.fbseen',JSON.stringify(seen))}catch(e){}})}
FB.checkReplies=checkReplies;
const isOwner=()=>FB.user&&String(FB.user.email||'').toLowerCase()==OWNER;
async function openFeedback(){const d=dlg(`<form method="dialog"><h2>Tilbakemeldinger</h2><p class="small" data-sum>Henter …</p><ul class="fbl" data-l></ul><div class="edrow"><button class="btn" value="ok">Lukk</button></div></form>`);
 try{const qs=await F.getDocs(F.query(F.collection(db,'feedback'),F.orderBy('t','desc'),F.limit(500)));const L=qs.docs.map(x=>({...x.data(),_id:x.id}));
  const cnt=[0,0,0,0,0];L.forEach(x=>{if(x.stars>=1&&x.stars<=5)cnt[x.stars-1]++});
  const sum=()=>{const avg=L.length?L.reduce((a,x)=>a+(+x.stars||0),0)/L.length:0;d.querySelector('[data-sum]').innerHTML=L.length?`<b>${L.length}</b> ${L.length==1?'tilbakemelding':'tilbakemeldinger'} · snitt <b>${String(avg.toFixed(1)).replace('.',',')}</b> av 5 stjerner`:'Ingen tilbakemeldinger ennå.'};sum();
  const ul=d.querySelector('[data-l]');ul.innerHTML=L.map(x=>{const dt=x.t&&x.t.toDate?x.t.toDate():null;return `<li><span class="st">${'★'.repeat(+x.stars||0)}${'☆'.repeat(5-(+x.stars||0))}</span> ${x.name?`<b class="fbname">${esc(x.name)}</b> `:'<span class="small">Anonym</span> · '}<span class="small">${dt?dt.toLocaleString('nb-NO',{day:'numeric',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit'}):''}</span><button type="button" class="tl fbdel" data-del="${esc(x._id)}">Slett</button>${x.text?`<p>${esc(x.text)}</p>`:''}<div class="fbans"><textarea rows="2" maxlength="1500" placeholder="Skriv et svar …" data-rt="${esc(x._id)}">${esc(x.reply||'')}</textarea><button type="button" class="btn" data-rep="${esc(x._id)}">${x.reply?'Oppdater svar':'Send svar'}</button><span class="small" data-rs="${esc(x._id)}">${x.reply?'Svar sendt.':(x.uid?'Personen er logget inn og ser svaret på brukeren sin.':'Personen ser svaret neste gang hen åpner siden på samme enhet.')}</span></div></li>`}).join('');
  ul.onclick=async e=>{const rb=e.target.closest('[data-rep]');if(rb){const id=rb.dataset.rep,ta=ul.querySelector(`[data-rt="${id}"]`),st=ul.querySelector(`[data-rs="${id}"]`),v=ta.value.trim().slice(0,1500);if(!v){st.textContent='Skriv et svar først.';return}rb.disabled=true;st.textContent='Sender …';try{await F.updateDoc(F.doc(db,'feedback',id),{reply:v,rt:F.serverTimestamp()});st.textContent='Svar sendt.';rb.textContent='Oppdater svar'}catch(err){console.warn(err);st.textContent=err&&err.code=='permission-denied'?'Ingen tilgang. Reglene i Firestore må oppdateres.':'Klarte ikke å sende svaret.'}rb.disabled=false;return}const b=e.target.closest('[data-del]');if(!b)return;if(!b.dataset.sure){b.dataset.sure=1;b.textContent='Trykk igjen for å slette';b.classList.add('sure');setTimeout(()=>{if(b.isConnected){delete b.dataset.sure;b.textContent='Slett';b.classList.remove('sure')}},4000);return}
   b.disabled=true;try{await F.deleteDoc(F.doc(db,'feedback',b.dataset.del));const i=L.findIndex(x=>x._id==b.dataset.del);if(i>=0){L.splice(i,1);cnt.fill(0);L.forEach(x=>{if(x.stars>=1&&x.stars<=5)cnt[x.stars-1]++})}b.closest('li').remove();sum()}catch(err){console.warn(err);b.disabled=false;b.textContent='Klarte ikke å slette'}}}
 catch(e){console.warn(e);d.querySelector('[data-sum]').textContent=e&&e.code=='permission-denied'?'Ingen tilgang. Sjekk at reglene i Firestore er oppdatert.':'Klarte ikke å hente tilbakemeldingene.'}}

function userDoc(){return F.doc(db,'users',FB.user.uid)}
function cardsCol(){return F.collection(db,'users',FB.user.uid,'cards')}

FB.queue=()=>{if(!FB.user)return;clearTimeout(saveT);saveT=setTimeout(saveUser,1200)};
async function saveUser(){if(!FB.user)return;const s=H().snapshot();const body={known:s.known,stars:s.stars,state:s.state,stateT:s.stateT||Date.now(),srs:s.srs||{},stat:s.stat||{},imgs:s.imgs||{},hideimg:s.hideimg||[],hidec:s.hidec||{},zst:s.zst||null,qa:s.qa||{}};
 const j=JSON.stringify(body);if(j==lastSaved)return;lastSaved=j;
 try{await F.setDoc(userDoc(),{...body,updated:F.serverTimestamp()},{merge:true})}catch(e){lastSaved='';console.warn(e)}}
let lastFetch=0;
async function refresh(){if(!FB.user||document.hidden||Date.now()-lastFetch<4000)return;const ae=document.activeElement;if(ae&&/^(INPUT|TEXTAREA)$/.test(ae.tagName)&&ae.value)return;lastFetch=Date.now();try{const snap=await F.getDoc(userDoc());if(snap.exists())H().applyUser(snap.data())}catch(e){console.warn(e)}}
function flush(){if(FB.user&&saveT){clearTimeout(saveT);saveT=null;saveUser()}}
document.addEventListener('visibilitychange',()=>{if(document.hidden)flush();else refresh()});
window.addEventListener('pagehide',flush);window.addEventListener('focus',refresh);
FB.putCard=async(id,body)=>{await F.setDoc(F.doc(db,'users',FB.user.uid,'cards',id),body)};
FB.delCard=async id=>{await F.deleteDoc(F.doc(db,'users',FB.user.uid,'cards',id))};
/* Egne bilder lagres som egne dokumenter med id som starter på «~», så de ikke lastes sammen med kortene */
const imgDoc=k=>F.doc(db,'users',FB.user.uid,'cards','~img_'+String(k).replace(/\//g,'_'));
FB.putImg=async(k,body)=>{await F.setDoc(imgDoc(k),body)};
FB.getImg=async k=>{const s=await F.getDoc(imgDoc(k));return s.exists()?s.data():null};
FB.delImg=async k=>{await F.deleteDoc(imgDoc(k))};

async function onUser(u){
 if(unsubCards){unsubCards();unsubCards=null}
 FB.user=u||null;FB.authed=true;if(btn)btn.hidden=false;
 setTimeout(()=>checkReplies().catch(()=>{}),2500);
 if(btn)btn.textContent=u?(u.displayName||u.email||'Min bruker').split(' ')[0]:'Logg inn';
 if(!u){try{H().setCards(JSON.parse(localStorage.getItem('afb.mine')||'[]'))}catch(e){}H().rerender();return}
 try{
  lastFetch=Date.now();const snap=await F.getDoc(userDoc());const d=snap.exists()?snap.data():null;
  H().applyUser(d);
  let first=true;
  unsubCards=F.onSnapshot(F.query(cardsCol(),F.where(F.documentId(),'<','~')),qs=>{
   const list=qs.docs.map(x=>({...x.data(),_id:x.id}));
   const local=H().setCards(list);
   if(first){first=false;const have=new Set(list.map(x=>x._id));const miss=local.filter(x=>!have.has(x._id));
    miss.forEach(x=>{const {_id,...b}=x;FB.putCard(_id,b).catch(()=>{})});
    if(miss.length){try{localStorage.setItem('afb.mine','[]')}catch(e){}H().toast(`${miss.length} kort fra denne nettleseren ble lagret på brukeren din.`)}}
   H().rerender()},e=>console.warn(e));
  saveUser();
 }catch(e){console.warn(e);H().toast('Klarte ikke å hente data fra brukeren din.')}
}

function dlg(html){document.getElementById('authDlg')?.remove();const d=document.createElement('dialog');d.id='authDlg';d.className='ed';d.innerHTML=html;document.body.appendChild(d);d.addEventListener('close',()=>d.remove());d.showModal();return d}
const esc=s=>H().esc(s);

function openAuth(mode){mode=mode||'login';
 const isNew=mode=='new';
 const d=dlg(`<form><h2>${isNew?'Lag bruker':'Logg inn'}</h2>
  <p class="small">${isNew?'Med en bruker lagres kortene du kan, stjernene, egne kort og hvor du slapp, og du kan fortsette på en annen enhet.':'Fortsett der du slapp, på hvilken som helst enhet.'}</p>
  <button type="button" class="btn gbtn" data-g><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>Fortsett med Google</button>
  <div class="or">eller med e-post</div>
  ${isNew?'<label>Navn<input name="name" autocomplete="name" placeholder="F.eks. Josefine"></label>':''}
  <label>E-post<input name="email" type="email" autocomplete="email" required></label>
  <label>Passord<input name="pw" type="password" autocomplete="${isNew?'new-password':'current-password'}" minlength="6" required></label>
  <p class="err" id="aErr"></p>
  <div class="edrow"><button class="btn pri" type="submit">${isNew?'Lag bruker':'Logg inn'}</button><button class="btn" type="button" data-x>Avbryt</button><span style="flex:1"></span>${isNew?'':'<button class="tl" type="button" data-reset>Glemt passord?</button>'}</div>
  <p class="switch">${isNew?'Har du allerede en bruker? <button type="button" data-sw="login">Logg inn</button>':'Ny her? <button type="button" data-sw="new">Lag bruker</button>'}</p></form>`);
 const f=d.querySelector('form'),err=d.querySelector('#aErr');
 d.querySelector('[data-x]').onclick=()=>d.close();
 d.querySelector('[data-sw]').onclick=e=>{d.close();openAuth(e.target.dataset.sw)};
 const gb=d.querySelector('[data-g]');gb.onclick=async()=>{if(gb.dataset.busy)return;gb.dataset.busy=1;gb.disabled=true;err.textContent='';try{await A.signInWithPopup(auth,new A.GoogleAuthProvider());d.close();H().toast('Du er logget inn.')}catch(e){if(e&&e.code==='auth/cancelled-popup-request'){if(!FB.user)err.textContent='Innloggingsvinduet ble lukket. Trykk én gang til på «Fortsett med Google».'}else err.textContent=msg(e)}finally{delete gb.dataset.busy;gb.disabled=false}};
 const rs=d.querySelector('[data-reset]');if(rs)rs.onclick=async()=>{const em=f.email.value.trim();if(!em){err.textContent='Skriv e-posten din først.';return}try{await A.sendPasswordResetEmail(auth,em);err.style.color='var(--ok)';err.textContent='Vi har sendt deg en e-post for å lage nytt passord.'}catch(e){err.style.color='';err.textContent=msg(e)}};
 f.onsubmit=async e=>{e.preventDefault();err.textContent='';const b=f.querySelector('[type=submit]');b.disabled=true;
  try{const em=f.email.value.trim(),pw=f.pw.value;
   if(isNew){const c=await A.createUserWithEmailAndPassword(auth,em,pw);const n=f.name.value.trim();if(n){await A.updateProfile(c.user,{displayName:n});if(btn)btn.textContent=n.split(' ')[0]}H().toast('Brukeren er laget. Velkommen!')}
   else{await A.signInWithEmailAndPassword(auth,em,pw);H().toast('Du er logget inn.')}
   d.close()}catch(e2){err.textContent=msg(e2)}finally{b.disabled=false}};
 f.email.focus();
}
function openAccount(){const u=FB.user;
 const d=dlg(`<form method="dialog"><h2>Min bruker</h2><p style="margin-bottom:6px">${esc(u.displayName||'')}${u.displayName?'<br>':''}<span class="small">${esc(u.email||'')}</span></p>
  <p class="small" style="margin:0">Alt du gjør følger med når du logger inn på mobil, nettbrett eller en annen PC: statistikk, svar på eksamensoppgaver og <i>Skriv svaret</i>, kortene du kan, stjerner, egne og redigerte kort og hvor du slapp.</p>
  <div style="display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin:12px 0 16px">${isOwner()?'<button class="btn" type="button" data-fb>Se tilbakemeldinger</button>':''}${window.jigAvail&&window.jigAvail()?`<button class="btn" type="button" data-jigt>${window.jigIsOn()?'Slå av':'Slå på'} puslespillet «Bit for bit»</button>${window.jigIsOn()?'<button class="btn" type="button" data-jig>Start «Bit for bit» på nytt</button>':''}`:''}</div><div class="edrow"><button class="btn" value="ok">Lukk</button><span style="flex:1"></span><button class="btn danger" type="button" data-out>Logg ut</button></div></form>`);
 const fbb=d.querySelector('[data-fb]');if(fbb)fbb.onclick=()=>{d.close();openFeedback()};
 const jt=d.querySelector('[data-jigt]');if(jt)jt.onclick=()=>{window.jigSet(!window.jigIsOn());d.close()};
 const jg=d.querySelector('[data-jig]');if(jg)jg.onclick=()=>{if(window.jigReset(jg))d.close()};
 d.querySelector('[data-out]').onclick=async()=>{await saveUser();await A.signOut(auth);d.close();H().toast('Du er logget ut.')};
}
})();
