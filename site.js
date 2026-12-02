const lb=document.getElementById('lb');
if(lb){const big=lb.querySelector('img');
document.querySelectorAll('figure.slab button').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');big.src=i.src;big.alt=i.alt;lb.showModal()}));
lb.addEventListener('click',()=>lb.close());}
