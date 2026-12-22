(function(){
var tabs=document.querySelectorAll('.tab'),panels=document.querySelectorAll('.panel');
function go(i){tabs.forEach(function(t,k){t.classList.toggle('on',k===i)});panels.forEach(function(p,k){p.classList.toggle('on',k===i)});
var el=document.querySelector('.demo');if(el){window.scrollTo({top:el.offsetTop-70,behavior:'smooth'})}
document.querySelectorAll('.panel.on tr.r').forEach(function(r,n){r.style.animationDelay=(n*60)+'ms'})}
tabs.forEach(function(t){t.addEventListener('click',function(){go(+t.dataset.step)})});
document.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
document.querySelectorAll('.f').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.f').forEach(function(x){x.classList.toggle('on',x===b)});
document.querySelectorAll('tr.r').forEach(function(r){r.style.display=(b.dataset.f==='all'||r.classList.contains(b.dataset.f))?'':'none'})})});
})();
