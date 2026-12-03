const lb=document.getElementById('lb');
if(lb){const big=lb.querySelector('img');
document.querySelectorAll('figure.slab button,.gallery button').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');big.src=b.dataset.full||i.currentSrc||i.src;big.alt=i.alt;lb.showModal()}));
lb.addEventListener('click',()=>lb.close());}
