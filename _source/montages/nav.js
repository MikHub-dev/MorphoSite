(function(){var d=document,s=d.currentScript&&d.currentScript.closest?d.currentScript.closest('svg'):null;if(!s)s=d.documentElement;
if(!s.setCurrentTime)return;
var $=function(q){return s.querySelector(q)},tabs=[].slice.call(s.querySelectorAll('.tab')),
deb=tabs.map(function(g){return +g.getAttribute('data-t')}),fin=tabs.map(function(g){return +g.getAttribute('data-e')}),T=fin[fin.length-1];
['#retour','#pause','#avance','#barre'].forEach(function(q){$(q).style.display=''});
function temps(){return s.getCurrentTime()%T}
function etape(){var t=temps(),i=deb.length-1;while(i>0&&t<deb[i])i--;return i}
function lecture(on){on?s.unpauseAnimations():s.pauseAnimations();var x=on?'❚❚ Pause':'▶ Lecture',h=d.querySelector('[data-nav=pause]');$('#pause text').textContent=x;if(h)h.textContent=x}
function aller(i){i=(i+deb.length)%deb.length;s.setCurrentTime(deb[i]+.01);lecture(true)}
function bascule(){lecture(s.animationsPaused())}
function bouton(g,f){g.addEventListener('click',function(e){f();if(e.detail&&g.blur)g.blur()});g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();f()}})}
bouton($('#retour'),function(){aller(etape()-1)});bouton($('#avance'),function(){aller(etape()+1)});bouton($('#pause'),bascule);
tabs.forEach(function(g,i){bouton(g,function(){aller(i)})});
d.addEventListener('keydown',function(e){if(e.target.closest&&e.target.closest('button,a,pre'))return;if(e.key==='ArrowLeft')aller(etape()-1);else if(e.key==='ArrowRight')aller(etape()+1);else if(e.key===' ')bascule();else return;e.preventDefault()});
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)lecture(false);
[].forEach.call(d.querySelectorAll('[data-nav]'),function(g){var n=g.getAttribute('data-nav');g.addEventListener('click',function(){n==='pause'?bascule():aller(etape()+(+n))})});
var b=$('#barre'),glisse=false,jouait=false;
function viser(e){var p=s.createSVGPoint();p.x=e.clientX;p.y=e.clientY;p=p.matrixTransform(s.getScreenCTM().inverse());
var i=Math.max(0,Math.min(deb.length-1,Math.floor((p.x-40)/132))),k=Math.max(0,Math.min(.995,(p.x-40-i*132)/124));s.setCurrentTime(deb[i]+.01+k*(fin[i]-deb[i]-.02))}
b.addEventListener('pointerdown',function(e){glisse=true;jouait=!s.animationsPaused();s.pauseAnimations();try{b.setPointerCapture(e.pointerId)}catch(_){}viser(e);e.preventDefault()});
b.addEventListener('pointermove',function(e){if(glisse)viser(e)});
['pointerup','pointercancel'].forEach(function(n){b.addEventListener(n,function(){if(glisse){glisse=false;lecture(jouait)}})});
})();