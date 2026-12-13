// right after the first screen is painted: the fonts used further down the page; after the page has loaded: the decorative stone texture
requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(()=>{const f=document.getElementById('f2');if(f)f.rel='stylesheet'},0)));
addEventListener('load',()=>setTimeout(()=>document.documentElement.classList.add('lz'),200));
const lb=document.getElementById('lb');
if(lb){const big=lb.querySelector('img');
document.querySelectorAll('figure.slab button,.gallery button,.lot-main').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');big.src=b.dataset.full||i.currentSrc||i.src;big.alt=i.alt;lb.showModal()}));
lb.addEventListener('click',()=>lb.close());}

// enquiry form: files upload to Cloudinary (same account as the live form); the message posts to the form endpoint when one is set,
// otherwise the visitor's email app opens with everything filled in, including links to the uploaded files
const MS_FORM={endpoint:'https://script.google.com/macros/s/AKfycbwBNl2M74g4-VO6Qep5oK0jWWDIUzVwTQp4aDrnPSxiARchpXRabLGKBQuYUvTrKT4C/exec',to:'info@marlastone.co.uk',cloud:'jxsoszmk',preset:'website_enquiry',maxFiles:10,maxMB:10};
const ef=document.getElementById('enquiry');
if(ef){const files=[],list=document.getElementById('file-list'),note=document.getElementById('file-message'),drop=document.getElementById('file-drop'),inp=document.getElementById('file-input'),st=document.getElementById('form-status');
 const size=n=>n>1048576?(n/1048576).toFixed(1)+' MB':Math.max(1,Math.round(n/1024))+' KB';
 const render=()=>{list.innerHTML='';files.forEach(f=>{const r=document.createElement('div');r.className='file-row'+(f.status==='error'?' is-error':'');
  const n=document.createElement('span');n.className='file-name';n.textContent=f.name;const m=document.createElement('span');m.className='file-meta';m.textContent=f.status==='uploading'?Math.round(f.progress*100)+'%':f.status==='error'?'Failed':size(f.size);
  const x=document.createElement('button');x.type='button';x.className='file-remove';x.setAttribute('aria-label','Remove '+f.name);x.textContent='×';x.addEventListener('click',()=>{files.splice(files.indexOf(f),1);render()});
  const b=document.createElement('span');b.className='file-bar';b.style.width=(f.status==='uploading'?f.progress*100:0)+'%';r.append(n,m,x,b);list.append(r)})};
 const upload=file=>{const f={name:file.name,size:file.size,status:'uploading',progress:0,url:''};files.push(f);render();
  const img=/^image\/(jpeg|png|webp|gif|tiff|heic|heif)$/.test(file.type)||/\.(jpe?g|png|webp|gif|tiff?|heic|heif)$/i.test(file.name);
  const fd=new FormData();fd.append('file',file);fd.append('upload_preset',MS_FORM.preset);const x=new XMLHttpRequest();x.open('POST',`https://api.cloudinary.com/v1_1/${MS_FORM.cloud}/${img?'image':'raw'}/upload`);
  x.upload.onprogress=e=>{if(e.lengthComputable){f.progress=e.loaded/e.total;render()}};x.onload=()=>{try{const r=JSON.parse(x.responseText);if(x.status<300&&r.secure_url){f.status='done';f.url=r.secure_url}else f.status='error'}catch{f.status='error'}render()};
  x.onerror=()=>{f.status='error';render()};x.send(fd)};
 const add=l=>{note.textContent='';[...(l||[])].forEach(file=>{if(files.length>=MS_FORM.maxFiles){note.textContent=`Up to ${MS_FORM.maxFiles} files. Please email any others.`;return}
  if(file.size>MS_FORM.maxMB*1048576){note.textContent=`${file.name} is over ${MS_FORM.maxMB} MB. Please email larger files.`;return}upload(file)})};
 drop.addEventListener('click',()=>inp.click());drop.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();inp.click()}});
 drop.addEventListener('dragover',e=>{e.preventDefault();drop.classList.add('is-over')});drop.addEventListener('dragleave',()=>drop.classList.remove('is-over'));
 drop.addEventListener('drop',e=>{e.preventDefault();drop.classList.remove('is-over');add(e.dataTransfer.files)});inp.addEventListener('change',()=>{add(inp.files);inp.value=''});
 ef.addEventListener('submit',async e=>{e.preventDefault();st.className='ct-msg';
  if(ef.dataset.sending==='true')return;if(!ef.reportValidity())return;
  if(files.some(f=>f.status==='uploading')){st.textContent='Please wait a moment, your files are still uploading.';return}
  const d=Object.fromEntries(new FormData(ef));if(d.website)return;delete d.website;const done=files.filter(f=>f.status==='done');
  const text=`Name: ${d.name}\nEmail: ${d.email}\nI am a: ${d.role}\nPhone: ${d.phone||'-'}\nProject location: ${d.location||'-'}\n\n${d.message}`+(done.length?'\n\nFiles:\n'+done.map((f,i)=>`(${i+1}) ${f.name}: ${f.url}`).join('\n'):'');
  const mailto=()=>{location.href=`mailto:${MS_FORM.to}?subject=${encodeURIComponent('Project enquiry from '+d.name)}&body=${encodeURIComponent(text)}`;st.textContent='Your email app has opened with your message. Press send there to reach us.'};
  if(!MS_FORM.endpoint){mailto();return}
  const btn=ef.querySelector('[type=submit]');ef.dataset.sending='true';btn.disabled=true;const lbl=btn.textContent;btn.textContent='Sending…';st.textContent='Sending your enquiry…';
  try{const r=await fetch(MS_FORM.endpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({site:'marlastone.co.uk',page:location.pathname,Name:d.name,Email:d.email,'I am a':d.role,Phone:d.phone,'Project location':d.location,'Your project':d.message,Files:done.map(f=>({name:f.name,url:f.url}))}),signal:AbortSignal.timeout(30000)});
   const j=await r.json();if(!r.ok||j.success!==true)throw 0;ef.reset();files.length=0;render();st.textContent='Thank you. Your enquiry has been sent and we will reply within one working day.';
   let dg=document.getElementById('sent');if(!dg){dg=document.createElement('dialog');dg.id='sent';dg.innerHTML='<span aria-hidden="true">✓</span><h2>Thank you, your enquiry has been sent</h2><p>We have received your message and will reply within one working day.</p><button type="button">Close</button>';document.body.append(dg);dg.querySelector('button').addEventListener('click',()=>dg.close());dg.addEventListener('click',e=>{if(e.target===dg)dg.close()})}
   dg.showModal()}
  catch{st.className='ct-msg err';st.textContent='Sorry, the form could not be sent. Your email app will open instead.';mailto()}
  ef.dataset.sending='false';btn.disabled=false;btn.textContent=lbl})}

// stock page: thumbnails swap the main photo
const lm=document.querySelector('.lot-main img');
if(lm){document.querySelectorAll('.lot-thumbs button').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');lm.srcset=i.srcset;lm.src=i.src;lm.alt=i.alt;document.querySelectorAll('.lot-thumbs button').forEach(x=>x.removeAttribute('aria-current'));b.setAttribute('aria-current','true')}))}

// home hero: two photos, arrows and a slow automatic change
const hh=document.getElementById('hm-hero');
if(hh){const im=[...hh.querySelectorAll(':scope>img,:scope>picture>img')];let i=0,t;const ph=matchMedia('(max-width:600px)').matches;const ld=e=>{if(e&&e.dataset.src){if(ph&&e.dataset.srcp){e.src=e.dataset.srcp}else{e.srcset=e.dataset.srcset||'';e.src=e.dataset.src}delete e.dataset.src}};const near=()=>{ld(im[(i+1)%im.length]);ld(im[(i-1+im.length)%im.length])};addEventListener('load',()=>setTimeout(near,1500));const go=d=>{im[i].classList.remove('on');i=(i+d+im.length)%im.length;ld(im[i]);im[i].classList.add('on');near();clearInterval(t);t=setInterval(()=>go(1),7000)};
hh.querySelector('.hm-prev').addEventListener('click',()=>go(-1));hh.querySelector('.hm-next').addEventListener('click',()=>go(1));t=setInterval(()=>go(1),7000)}

// category pages: filter the material cards by colour
const mf=document.getElementById('mfilter');
if(mf){mf.addEventListener('change',()=>{document.querySelectorAll('#mgrid .mc').forEach(c=>{c.hidden=!!mf.value&&c.dataset.c!==mf.value})})}

(function(){var s=document.querySelector('.qstats');if(!s||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;var bs=s.querySelectorAll('b[data-n]');var io=new IntersectionObserver(function(e){if(!e[0].isIntersecting)return;io.disconnect();bs.forEach(function(b,i){var t=b.dataset.n,m=t.match(/^([\d,.]+)(.*)$/);if(!m)return;var raw=m[1],num=parseFloat(raw.replace(/,/g,'')),dec=(raw.split('.')[1]||'').length,com=raw.indexOf(',')>-1,start=num>1900&&num<2100?1950:0,t0=performance.now()+650+i*150;function f(n){var p=Math.max(0,Math.min(1,(n-t0)/1700)),v=start+(num-start)*(1-Math.pow(1-p,3)),x=v.toFixed(dec);if(com)x=Number(x).toLocaleString('en-GB');b.textContent=x+m[2];if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.4});io.observe(s)})();

(function(){var h=document.getElementById('hm-hero')||document.querySelector('.hero');if(!h||matchMedia('(max-width:820px),(prefers-reduced-motion: reduce)').matches)return;var im=h.querySelectorAll(':scope>img,:scope>picture>img,:scope>video'),tk=0;function u(){tk=0;var y=window.scrollY;if(y>innerHeight*1.2)return;var v='0 '+(y*.4).toFixed(1)+'px';for(var i=0;i<im.length;i++)im[i].style.translate=v}addEventListener('scroll',function(){if(!tk){tk=1;requestAnimationFrame(u)}},{passive:true})})();


document.querySelectorAll('video[data-rate]').forEach(function(v){var r=parseFloat(v.dataset.rate)||1;var s=function(){v.playbackRate=r};s();v.addEventListener('loadedmetadata',s);v.addEventListener('play',s)});

document.querySelectorAll('.mstrip a[href^="#"]').forEach(function(a){a.addEventListener('click',function(){var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;document.querySelectorAll('.otile.hov').forEach(function(x){x.classList.remove('hov')});setTimeout(function(){t.classList.add('hov');setTimeout(function(){t.classList.remove('hov')},3500)},650)})});

if(/[?&]nav=glass/.test(location.search))document.documentElement.classList.add('navglass');if(/[?&]nav=side/.test(location.search))document.documentElement.classList.add('navside');

(function(){if(matchMedia('(max-width:820px)').matches)return;var n=document.getElementById('nav'),s=document.querySelector('.hm-stock');if(!n||!s)return;function f(){var r=n.getBoundingClientRect(),h=s.offsetParent?s.offsetParent.getBoundingClientRect().top:0;s.style.top=(r.bottom-h+14)+'px'}f();addEventListener('resize',f);document.fonts&&document.fonts.ready.then(f)})();

(function(){var s=document.querySelector('.netsec');if(!s)return;if(!('IntersectionObserver' in window)){s.classList.add('in');return}var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){s.classList.add('in');o.disconnect()}},{threshold:.35});o.observe(s)})();
