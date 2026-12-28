(function(){
var d=document,$=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};
var ls={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
/* Menú */
var mb=$('.menu-b');
if(mb)mb.addEventListener('click',function(){var o=d.documentElement.classList.toggle('abierto');mb.setAttribute('aria-expanded',o);d.body.style.overflow=o?'hidden':''});
$$('.sub>button').forEach(function(b){b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';$$('.sub>button').forEach(function(x){x.setAttribute('aria-expanded','false')});b.setAttribute('aria-expanded',String(!o))})});
d.addEventListener('click',function(e){if(!e.target.closest('.sub'))$$('.sub>button').forEach(function(x){x.setAttribute('aria-expanded','false')})});
d.addEventListener('keydown',function(e){if(e.key!=='Escape')return;$$('.sub>button').forEach(function(x){x.setAttribute('aria-expanded','false')});if(d.documentElement.classList.contains('abierto')){mb.click();mb.focus()}});
/* Cookies: Google Analytics solo con consentimiento (art. 22.2 LSSI) */
var GA='G-0BFV875PX7';
function analitica(){if(window.gtag)return;var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;d.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',GA)}
function borra(){d.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_ga|^_gid|^_gat/.test(n)){d.cookie=n+'=;Max-Age=0;path=/';d.cookie=n+'=;Max-Age=0;path=/;domain=.'+location.hostname}})}
function aviso(){if($('.cookies'))return;var en=d.documentElement.lang==='en',c=d.createElement('div');c.className='cookies';c.setAttribute('role','region');c.setAttribute('aria-label','Cookies');
c.innerHTML=en?'<p>We would like to use Google Analytics cookies to count visits. Nothing loads unless you accept. <a href="politicadecookies.html">Cookie policy</a></p><div><button class="btn sec" data-c="no">Reject</button><button class="btn sec" data-c="si">Accept</button></div>':'<p>Queremos usar cookies de Google Analytics para contar visitas. No se carga nada si no aceptas. <a href="politicadecookies.html">Política de cookies</a></p><div><button class="btn sec" data-c="no">Rechazar</button><button class="btn sec" data-c="si">Aceptar</button></div>';
c.addEventListener('click',function(e){var v=e.target.getAttribute('data-c');if(!v)return;ls.set('ck',v+'|'+Date.now());v==='si'?analitica():borra();c.remove()});d.body.appendChild(c)}
var ck=(ls.get('ck')||'').split('|');
if(ck[0]&&Date.now()-ck[1]<15552e6){if(ck[0]==='si')analitica()}else aviso();
$$('[data-cookies]').forEach(function(b){b.addEventListener('click',aviso)});
/* Vídeo de portada: arranca solo y cada escena corresponde a un área */
var vd=$('.cine video');
if(vd){var E=[0,2.75,5.834,8.709],caras=$$('.caras a'),fija=-1,pb=$('.pausa'),parado=false;
var fin=function(i){return i<3?E[i+1]:vd.duration};
var pinta=function(){var t=vd.currentTime,k=0;E.forEach(function(s,i){if(t>=s-.01)k=i});
if(fija>-1&&(k!==fija||t>=fin(fija)-.09)){vd.currentTime=E[fija]+.04;k=fija;t=E[fija]}
caras.forEach(function(a,i){a.style.setProperty('--p',i===k?Math.min(1,Math.max(0,(t-E[i])/(fin(i)-E[i])||0)):0)});
if(!vd.paused)requestAnimationFrame(pinta)};
var bot=function(){pb.classList.toggle('ver',vd.paused);pb.setAttribute('aria-label',pb.getAttribute(vd.paused?'data-b':'data-a'))};
var arranca=function(){if(parado)return;vd.muted=true;var r=vd.play();if(r)r.catch(function(){})};
vd.addEventListener('playing',function(){vd.classList.add('on');bot();requestAnimationFrame(pinta)});vd.addEventListener('pause',bot);
pb.addEventListener('click',function(){parado=!vd.paused;parado?vd.pause():arranca()});
caras.forEach(function(a,i){var pon=function(){fija=i;if(vd.readyState>1){vd.currentTime=E[i]+.04;if(vd.paused)pinta()}},quita=function(){fija=-1};
a.addEventListener('mouseenter',pon);a.addEventListener('focus',pon);a.addEventListener('mouseleave',quita);a.addEventListener('blur',quita)});
if(matchMedia('(prefers-reduced-motion:reduce)').matches){parado=true;vd.removeAttribute('autoplay');vd.pause();vd.classList.add('on');bot()}
else{if(!vd.paused){vd.classList.add('on');requestAnimationFrame(pinta)}arranca();
/* si el navegador lo bloquea (ahorro de batería), arranca al primer gesto o al volver a la pestaña */
['touchstart','pointerdown','scroll','keydown'].forEach(function(x){addEventListener(x,function(){if(vd.paused)arranca()},{once:true,passive:true})});
d.addEventListener('visibilitychange',function(){if(!d.hidden&&vd.paused)arranca()})}}
/* Índice de página */
var ind=$('.ind');
if(ind){if(matchMedia('(max-width:900px)').matches)ind.open=false;
if('IntersectionObserver' in window){var ls2=$$('.ind a'),io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting)ls2.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+x.target.id)})})},{rootMargin:'-15% 0px -75% 0px'});$$('.texto>h2').forEach(function(h){io.observe(h)})}}
/* Blog */
var L=$('#lista');
if(L){var q=$('#busca'),f='',ps=$$('.post',L),nz=function(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')};
ps.forEach(function(p){p._t=nz(p.getAttribute('data-t'))});
var filtra=function(){var w=nz(q.value).split(/\s+/).filter(Boolean),n=0;ps.forEach(function(p){var ok=(!f||p.getAttribute('data-cat')===f)&&w.every(function(x){return p._t.indexOf(x)>-1});p.hidden=!ok;if(ok)n++});$('#vacio').hidden=n>0};
q.addEventListener('input',filtra);
var pon=function(v){f=v;$$('.chips button').forEach(function(b){var o=b.getAttribute('data-f')===f;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});filtra()};
$$('.chips button').forEach(function(b){b.addEventListener('click',function(){pon(b.getAttribute('data-f'));history.replaceState(null,'',f?'#'+f:location.pathname)})});
var h=location.hash.slice(1);if(h&&$('.chips [data-f="'+h+'"]'))pon(h)}
/* Tasa de alcoholemia */
var T=$('.tasa');
if(T){var r=$('input[type=range]',T),n=$('.chk input',T),v=$('.val b',T),o=$('output',T),c2=function(x){return x.toFixed(2).replace('.',',')};
var calc=function(){var x=+r.value,l=n.checked?.15:.25;T.classList.toggle('bajo',n.checked);$('.lim',T).style.left=l*100+'%';$('.lim',T).textContent=c2(l);v.textContent=c2(x);
o.innerHTML=x>.6?'<strong>Delito</strong>Superas 0,60 mg/l: el art. 379.2 CP castiga esta tasa aunque condujeras bien. Lo normal es un juicio rápido.':x>l?'<strong>Infracción administrativa</strong>Multa y puntos por la vía de Tráfico. Pero ojo: si el atestado describe síntomas de influencia, también puede haber delito por debajo de 0,60 mg/l.':'<strong>Dentro del límite administrativo</strong>Aun así, conducir bajo la influencia del alcohol puede ser delito si se acredita que afectaba a la conducción.'};
r.addEventListener('input',calc);n.addEventListener('change',calc);calc()}
/* Gastos de hipoteca: porcentaje que corresponde al banco */
var G=$('[data-gastos]');
if(G){var R={a:{n:.5,r:1,g:1,t:1,i:0},b:{n:.5,r:1,g:1,t:1,i:1},c:{n:1,r:1,g:1,t:0,i:1}};
var suma=function(){var k=R[$('select',G).value],s=0;$$('[data-g]',G).forEach(function(x){s+=Math.max(0,parseFloat(x.value)||0)*k[x.getAttribute('data-g')]});$('output b',G).textContent=s.toLocaleString('es-ES',{maximumFractionDigits:2})+' €'};
G.addEventListener('input',suma);G.addEventListener('submit',function(e){e.preventDefault()})}
/* Reseñas bajo demanda */
var rs=$('[data-resenas]');
if(rs)rs.addEventListener('click',function(){var w=$('#resenas-w');w.innerHTML='<div class="elfsight-app-ecfc4bf1-a4fd-4c39-94d2-d446cc6f50a6"></div>';var s=d.createElement('script');s.src='https://elfsightcdn.com/platform.js';d.body.appendChild(s);rs.remove()});
/* Formulario de consulta: avisos junto a cada campo y email o teléfono, basta uno */
var F=$('.hoja');
if(F){(function(){
var en=d.documentElement.lang==='en',c=F.elements,b=$('.envio .btn',F),bt=b.textContent,uno=$('#f-uno');
var T=en?{nombre:'Tell us your name.',email:'Check the email: something is missing.',uno:'Leave a phone number or an email so we can reply.',telefono:'Check the phone number: digits are missing.',mensaje:'Tell us briefly what happened.',privacidad:'Tick the box so we can answer you.',e:'Sending…'}
:{nombre:'Escribe tu nombre.',email:'Revisa el email: le falta algo.',uno:'Deja un teléfono o un email para poder contestarte.',telefono:'Revisa el teléfono: faltan cifras.',mensaje:'Cuéntanos en dos líneas qué ha pasado.',privacidad:'Marca la casilla para que podamos contestarte.',e:'Enviando…'};
F.noValidate=true;c.email.required=false;uno.hidden=false;
var falla=function(n){var v=c[n].value.trim();
if(n==='privacidad')return c[n].checked?'':T[n];
if(n==='telefono'){if(v)return v.replace(/\D/g,'').length<9?T[n]:'';return c.email.value.trim()?'':T.uno}
if(n==='email')return v&&!(c[n].validity.valid&&/\.[^.\s]+$/.test(v))?T[n]:'';
return v?'':T[n]};
var pinta=function(n){var m=falla(n),x=c[n],id='e-'+n,p=d.getElementById(id);
if(!m){if(p)p.remove();x.removeAttribute('aria-invalid');var o=x.getAttribute('data-d');o?x.setAttribute('aria-describedby',o):x.removeAttribute('aria-describedby');return true}
if(!p){p=d.createElement('p');p.className='error';p.id=id;x.closest('.campo').appendChild(p)}
p.textContent=m;x.setAttribute('aria-invalid','true');var q=x.getAttribute('data-d');x.setAttribute('aria-describedby',(q?q+' ':'')+id);return false};
var N=['nombre','telefono','email','mensaje','privacidad'];
c.mensaje.setAttribute('data-d','f-fecha');['telefono','email'].forEach(function(n){c[n].setAttribute('data-d','f-uno');c[n].setAttribute('aria-describedby','f-uno')});
N.forEach(function(n){c[n].addEventListener('input',function(){if(c[n].getAttribute('aria-invalid'))pinta(n);if(n==='email'&&c.telefono.getAttribute('aria-invalid'))pinta('telefono')})});
F.addEventListener('submit',function(e){var mal=N.filter(function(n){return !pinta(n)});if(mal.length){e.preventDefault();c[mal[0]].focus();return}b.disabled=true;b.textContent=T.e});
window.addEventListener('pageshow',function(){b.disabled=false;b.textContent=bt});
})()}
/* Salida rápida */
$$('.salir').forEach(function(b){b.addEventListener('click',function(){location.replace('https://www.aemet.es/')})});
})();
