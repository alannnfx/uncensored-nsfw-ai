function bust(){var c=document.getElementById('bust');if(!c)return;var x=c.getContext('2d'),img=new Image();img.src='media/venus-dots.png';
img.onload=function(){var w=img.width,h=img.height,t=document.createElement('canvas');t.width=w;t.height=h;var tx=t.getContext('2d');tx.drawImage(img,0,0);var d=tx.getImageData(0,0,w,h).data;
var dpr=Math.min(2,devicePixelRatio||1),W,Hh,cell,ox,oy,mx=-1e4,my=-1e4,t0=performance.now(),pts=[];
for(var y=0;y<h;y+=1)for(var i=0;i<w;i+=1){var k=(y*w+i)*4,a=d[k+3]/255;if(a<.4)continue;var l=d[k]/255;pts.push([i,y,Math.max(.18,Math.min(1,(1-l)*1.25+.12)),Math.random()])}
// stray pixels
for(var s=0;s<70;s++)pts.push([Math.random()*w,Math.random()*h,.25+Math.random()*.5,Math.random(),1]);
function rs(){var r=c.getBoundingClientRect();W=c.width=r.width*dpr;Hh=c.height=r.height*dpr;cell=Math.min(W/w,Hh/h);ox=(W-cell*w)/2;oy=(Hh-cell*h)/2}rs();addEventListener('resize',rs);
c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();mx=(e.clientX-r.left)*dpr;my=(e.clientY-r.top)*dpr});c.addEventListener('pointerleave',function(){mx=my=-1e4});
function fr(now){var p=RM?1:Math.min(1,(now-t0)/1600);x.clearRect(0,0,W,Hh);x.fillStyle='#f3efe6';
for(var n=0;n<pts.length;n++){var q=pts[n];if(!RM&&q[3]>p*1.15)continue;var px=ox+q[0]*cell,py=oy+q[1]*cell,sz=q[2]*cell*.92;
if(q[4]){x.globalAlpha=.18;}else x.globalAlpha=1;
var dx=px-mx,dy=py-my,dd=dx*dx+dy*dy,R=90*dpr;if(dd<R*R){var f=1-Math.sqrt(dd)/R;sz*=1-f*.7;px+=dx*f*.25;py+=dy*f*.25}
x.fillRect(px-sz/2,py-sz/2,sz,sz)}x.globalAlpha=1;requestAnimationFrame(fr)}requestAnimationFrame(fr)}}
function boot(){
document.querySelectorAll('img[data-src]').forEach(function(i){i.src=i.getAttribute('data-src')});
document.querySelectorAll('video[data-poster]').forEach(function(v){v.poster=v.getAttribute('data-poster')});
bust();
/*MOTION*/
var cards=[].slice.call(document.querySelectorAll('.card')),cur='all',q='',cnt=document.getElementById('cnt'),emp=document.getElementById('empty'),cntN=null;
function shownText(n){return window.I18N?I18N.f('{n} SHOWN',{n:n}):n+' SHOWN'}
document.addEventListener('i18n',function(){if(cntN!==null)cnt.textContent=shownText(cntN)});
function apply(){var n=0;cards.forEach(function(c){var ok=(cur==='all'||c.dataset.tags.split(' ').indexOf(cur)>-1)&&(!q||c.dataset.q.indexOf(q)>-1||c.textContent.toLowerCase().indexOf(q)>-1);c.classList.toggle('hide',!ok);if(ok){n++;c.classList.add('on','inok')}});cntN=n;cnt.textContent=shownText(n);emp.style.display=n?'none':'block';if(window.adsReflow)adsReflow()}
document.querySelectorAll('.f').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.f').forEach(function(x){x.classList.remove('on')});b.classList.add('on');cur=b.dataset.f;apply()})});
var qel=document.getElementById('q'),qclear=document.getElementById('qclear');
function syncClear(){if(qclear)qclear.hidden=!qel.value}
qel.addEventListener('input',function(e){q=e.target.value.trim().toLowerCase();syncClear();apply()});
if(qclear)qclear.addEventListener('click',function(){qel.value='';q='';syncClear();apply();qel.focus()});
qel.addEventListener('keydown',function(e){if(e.key==='Escape'){qel.value='';q='';syncClear();apply()}});
document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==qel&&!/input|textarea|select/i.test((document.activeElement||{}).tagName||'')){e.preventDefault();qel.focus()}});
document.querySelectorAll('[data-jump]').forEach(function(a){a.addEventListener('click',function(){var b=document.querySelector('.f[data-f="'+a.dataset.jump+'"]');if(b)b.click()})});
document.querySelectorAll('.cp').forEach(function(b){b.addEventListener('click',function(){var t=b.parentNode.querySelector('code').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent=window.I18N?I18N.t('Copied'):'Copied';setTimeout(function(){b.textContent=window.I18N?I18N.t('Copy'):'Copy'},1400)}).catch(function(){})})});
if(window.adsInit)adsInit();
}
var KEY='nsfwai_age_ok_v1';
function pass(){H.classList.remove('locked');boot()}
var ok=false;try{ok=localStorage.getItem(KEY)==='1'}catch(e){}
if(ok){pass()}
else{
var d=document.getElementById('dd'),m=document.getElementById('dm'),y=document.getElementById('dy'),err=document.getElementById('gerr'),errKey='';
function gerr(k){errKey=k;err.textContent=k&&window.I18N?I18N.t(k):k}
for(var i=1;i<=31;i++)d.add(new Option(i,i));['January','February','March','April','May','June','July','August','September','October','November','December'].forEach(function(n,k){m.add(new Option(n,k+1))});var Y=new Date().getFullYear();for(var j=Y;j>=Y-100;j--)y.add(new Option(j,j));
document.addEventListener('i18n',function(){gerr(errKey)});
document.getElementById('enter').addEventListener('click',function(){
if(!d.value||!m.value||!y.value){gerr('Please pick your date of birth.');return}
var now=new Date(),b=new Date(+y.value,+m.value-1,+d.value),age=now.getFullYear()-b.getFullYear();if(now<new Date(now.getFullYear(),b.getMonth(),b.getDate()))age--;
if(age<18){gerr('Sorry, you must be 18 or older to enter.');setTimeout(function(){location.replace('https://www.google.com')},1600);return}
try{localStorage.setItem(KEY,'1')}catch(e){}pass()});
document.getElementById('leave').addEventListener('click',function(){location.replace('https://www.google.com')});
}
