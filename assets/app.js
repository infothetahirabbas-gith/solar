
(function(){
var root=document.documentElement;
try{var t=localStorage.getItem('sd-theme');if(t)root.setAttribute('data-theme',t);}catch(e){}
var tb=document.getElementById('themeBtn');
if(tb)tb.addEventListener('click',function(){var n=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',n);try{localStorage.setItem('sd-theme',n)}catch(e){}});
var burger=document.getElementById('burger'),mnav=document.getElementById('mobileNav');
if(burger)burger.addEventListener('click',function(){var open=mnav.classList.toggle('open');burger.setAttribute('aria-expanded',open);});
var overlay=document.getElementById('searchOverlay'),sInput=document.getElementById('overlaySearch'),sRes=document.getElementById('overlayResults'),index=null,lastFocus=null;
function loadIndex(){if(index)return Promise.resolve(index);return fetch('/assets/search-index.json').then(function(r){return r.json()}).then(function(d){index=d;return d;}).catch(function(){index=[];return index;});}
function renderResults(el,q){q=q.trim().toLowerCase();if(!q){el.innerHTML='';return;}
 loadIndex().then(function(d){var hits=d.filter(function(x){return (x.title+' '+x.category+' '+x.desc+' '+x.keywords).toLowerCase().indexOf(q)>-1;}).slice(0,10);
 el.innerHTML=hits.length?hits.map(function(x){return '<a href="'+x.url+'"><strong>'+x.title+'</strong><br><span class="meta">'+x.category+'</span></a>';}).join(''):'<p class="meta">No results for that search. Try a broader term such as battery, panels or charging.</p>';});}
function openSearch(){lastFocus=document.activeElement;overlay.classList.add('open');sInput.focus();}
function closeSearch(){overlay.classList.remove('open');if(lastFocus)lastFocus.focus();}
var so=document.getElementById('searchBtn');if(so)so.addEventListener('click',openSearch);
var sc=document.getElementById('searchClose');if(sc)sc.addEventListener('click',closeSearch);
if(overlay)overlay.addEventListener('click',function(e){if(e.target===overlay)closeSearch();});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&overlay&&overlay.classList.contains('open'))closeSearch();});
if(sInput)sInput.addEventListener('input',function(){renderResults(sRes,sInput.value);});
var pageSearch=document.getElementById('pageSearch'),pageRes=document.getElementById('pageResults');
if(pageSearch){var q=new URLSearchParams(location.search).get('q')||'';pageSearch.value=q;renderResults(pageRes,q);
 pageSearch.addEventListener('input',function(){renderResults(pageRes,pageSearch.value);});}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.08});
 document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});}
else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in');});}
var bar=document.getElementById('progress'),toTop=document.getElementById('toTop');
window.addEventListener('scroll',function(){var h=document.documentElement;var max=h.scrollHeight-h.clientHeight;
 if(bar)bar.style.width=(max>0?(h.scrollTop/max*100):0)+'%';
 if(toTop)toTop.style.display=h.scrollTop>700?'inline-flex':'none';},{passive:true});
if(toTop)toTop.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
var yr=document.getElementById('year');if(yr)yr.textContent=new Date().getFullYear();
document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
 if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){b.textContent='Link copied';});});});
document.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
 var n=f.querySelector('.form-note');if(n)n.textContent='This form is not connected yet, so nothing was sent. See the contact page for status.';});});
})();
