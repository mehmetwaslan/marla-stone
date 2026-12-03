const lb=document.getElementById('lb');
if(lb){const big=lb.querySelector('img');
document.querySelectorAll('figure.slab button,.gallery button,.lot-main').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');big.src=b.dataset.full||i.currentSrc||i.src;big.alt=i.alt;lb.showModal()}));
lb.addEventListener('click',()=>lb.close());}

// enquiry form: posts to the form endpoint when one is configured, otherwise opens the visitor's email app with the message filled in
const MS_FORM={endpoint:'',to:'info@marlastone.co.uk'};
const ef=document.getElementById('enquiry');
if(ef){ef.addEventListener('submit',async e=>{e.preventDefault();
 const st=document.getElementById('form-status');st.className='form-status';
 if(ef.dataset.sending==='true')return;
 if(!ef.reportValidity()){return}
 const d=Object.fromEntries(new FormData(ef));if(d.website)return;delete d.website;
 const text=`Name: ${d.name}\nEmail: ${d.email}\nI am a: ${d.role}\nPhone: ${d.phone||'-'}\nProject location: ${d.location||'-'}\n\n${d.message}`;
 const mailto=()=>{location.href=`mailto:${MS_FORM.to}?subject=${encodeURIComponent('Project enquiry from '+d.name)}&body=${encodeURIComponent(text)}`;st.textContent='Your email app has opened with your message. Press send there to reach us.'};
 if(!MS_FORM.endpoint){mailto();return}
 ef.dataset.sending='true';st.textContent='Sending…';
 try{const r=await fetch(MS_FORM.endpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({site:'marlastone.co.uk',page:location.pathname,...d}),signal:AbortSignal.timeout(30000)});
  if(!r.ok)throw 0;ef.reset();st.textContent='Thank you. Your enquiry has been sent and we will reply within one working day.'}
 catch{st.className='form-status err';st.textContent='Sorry, the form could not be sent. Your email app will open instead.';mailto()}
 ef.dataset.sending='false'})}

// stock page: thumbnails swap the main photo
const lm=document.querySelector('.lot-main img');
if(lm){document.querySelectorAll('.lot-thumbs button').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');lm.srcset=i.srcset;lm.src=i.src;lm.alt=i.alt;document.querySelectorAll('.lot-thumbs button').forEach(x=>x.removeAttribute('aria-current'));b.setAttribute('aria-current','true')}))}

// home hero: two photos, arrows and a slow automatic change
const hh=document.getElementById('hm-hero');
if(hh){const im=[...hh.querySelectorAll(':scope>img')];let i=0,t;const go=d=>{im[i].classList.remove('on');i=(i+d+im.length)%im.length;im[i].loading='eager';im[i].classList.add('on');clearInterval(t);t=setInterval(()=>go(1),7000)};
hh.querySelector('.hm-prev').addEventListener('click',()=>go(-1));hh.querySelector('.hm-next').addEventListener('click',()=>go(1));t=setInterval(()=>go(1),7000)}
