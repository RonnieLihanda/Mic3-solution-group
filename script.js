const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

(function(){var h=document.querySelector('header'),n=h&&h.querySelector('nav');if(!n)return;
var b=document.createElement('button');b.className='menu-btn';b.setAttribute('aria-label','Menu');b.innerHTML='<span></span>';
h.insertBefore(b,n);b.addEventListener('click',function(){h.classList.toggle('open')});
var mq=window.matchMedia('(max-width:820px)');
n.querySelectorAll('.dd').forEach(function(d){var p=d.querySelector(':scope>a'),m=d.querySelector('.dd-menu');if(!p||!m)return;
var all=document.createElement('a');all.href=p.getAttribute('href');all.className='dd-all';all.innerHTML='<b>All '+p.textContent.toLowerCase()+'</b>';m.insertBefore(all,m.firstChild);
p.addEventListener('click',function(e){if(!mq.matches)return;e.preventDefault();var was=d.classList.contains('exp');n.querySelectorAll('.dd.exp').forEach(function(x){x.classList.remove('exp')});if(!was)d.classList.add('exp')})});
n.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(e){if(a.parentNode.classList&&a.parentNode.classList.contains('dd')&&mq.matches)return;h.classList.remove('open')})});})();
