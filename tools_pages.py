"""Free tools pages: the stone slab calculator."""
from build import shell, write, E
import pages as P

CALC_CSS = '''
.calc{max-width:1060px;margin:0 auto 60px;padding:0 20px;font-family:Figtree,Arial,sans-serif;color:#3d2f26}
.calc .lede{font-size:17px;line-height:1.6;max-width:760px;margin:8px 0 26px}
.calc .box{background:#fff;border:1px solid #e6dfd3;border-radius:14px;padding:22px;margin-bottom:20px}
.calc h2{font:500 19px/1.3 Figtree,Arial,sans-serif;margin:0 0 14px}
.calc table{width:100%;border-collapse:collapse}
.calc th{font:500 12px/1 Inter,Arial,sans-serif;letter-spacing:1.4px;text-transform:uppercase;text-align:left;padding:0 6px 8px;color:#7a6a5d}
.calc td{padding:4px 6px}
.calc input[type=text],.calc input[type=number]{width:100%;box-sizing:border-box;padding:9px 10px;border:1px solid #d9d0c2;border-radius:8px;font:15px Figtree,Arial,sans-serif;background:#fbfaf7}
.calc input[type=number]{max-width:110px}
.calc .row-del{border:0;background:none;font-size:20px;color:#a08c7c;cursor:pointer}
.calc .btn{display:inline-block;padding:11px 20px;border-radius:999px;border:1px solid #3d2f26;background:#3d2f26;color:#fff;font:500 14px Figtree,Arial,sans-serif;cursor:pointer;margin:12px 8px 0 0}
.calc .btn.ghost{background:none;color:#3d2f26}
.calc .slabsize{display:flex;flex-wrap:wrap;gap:16px;align-items:end}
.calc .slabsize label{display:block;font-size:13px;color:#7a6a5d;margin-bottom:5px}
.calc .chk{display:flex;gap:8px;align-items:center;font-size:15px}
.calc .result{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:18px}
.calc .result div{background:#f6f1e9;border-radius:12px;padding:16px}
.calc .result b{display:block;font:400 32px/1.1 "Bodoni Moda",Georgia,serif;color:#3d2f26}
.calc .result span{font-size:13px;color:#7a6a5d}
.calc .warn{background:#fbeee6;border-radius:10px;padding:12px 14px;margin-bottom:14px;font-size:15px}
.calc .slabs{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.calc .slabs figure{margin:0}.calc .slabs figcaption{font-size:13px;color:#7a6a5d;margin-top:6px}
.calc .slabs svg{width:100%;height:auto;display:block}
.calc .prose{margin-top:34px}.calc .prose p,.calc .prose li{font-size:16px;line-height:1.65}
@media(max-width:620px){.calc th:nth-child(1),.calc td:nth-child(1){display:none}.calc input[type=number]{max-width:none}}
'''

CALC_JS = r'''
(function(){
const EDGE=10, KERF=0.4;
const tb=document.getElementById('pcs'), out=document.getElementById('out');
const ex=[['Kitchen worktop',260,65,1],['Island top',240,100,1],['Splashback',260,60,1],['Vanity top',120,55,2]];
function addRow(r){r=r||['',0,0,1];const tr=document.createElement('tr');
 tr.innerHTML='<td><input type="text" aria-label="Piece name" placeholder="e.g. Vanity top"></td><td><input type="number" min="1" aria-label="Length in cm"></td><td><input type="number" min="1" aria-label="Width in cm"></td><td><input type="number" min="1" value="1" aria-label="Quantity"></td><td><button type="button" class="row-del" aria-label="Remove piece">×</button></td>';
 const i=tr.querySelectorAll('input');i[0].value=r[0];if(r[1])i[1].value=r[1];if(r[2])i[2].value=r[2];i[3].value=r[3];
 tr.querySelector('.row-del').onclick=()=>{tr.remove()};tb.appendChild(tr);}
ex.forEach(addRow);
document.getElementById('add').onclick=()=>addRow();
function pack(pcs,W,H,rot){ // MaxRects, best short side fit
 const slabs=[];
 for(const p of pcs){let best=null;
  const tryIn=(s,si)=>{for(const f of s.free){for(const o of (rot&&p.w!==p.h?[[p.w,p.h,0],[p.h,p.w,1]]:[[p.w,p.h,0]])){
    if(o[0]<=f.w+1e-9&&o[1]<=f.h+1e-9){const sc=Math.min(f.w-o[0],f.h-o[1]);if(!best||sc<best.sc)best={sc,si,x:f.x,y:f.y,w:o[0],h:o[1],r:o[2]};}}}};
  slabs.forEach(tryIn);
  if(!best){const s={free:[{x:0,y:0,w:W,h:H}],parts:[]};slabs.push(s);best=null;tryIn(s,slabs.length-1);if(!best)return {err:p};}
  const s=slabs[best.si];const pw=best.w+KERF,ph=best.h+KERF;s.parts.push({n:p.n,x:best.x,y:best.y,w:best.w,h:best.h,r:best.r});
  const nf=[];for(const f of s.free){
   if(best.x>=f.x+f.w||best.x+pw<=f.x||best.y>=f.y+f.h||best.y+ph<=f.y){nf.push(f);continue;}
   if(best.x>f.x)nf.push({x:f.x,y:f.y,w:best.x-f.x,h:f.h});
   if(best.x+pw<f.x+f.w)nf.push({x:best.x+pw,y:f.y,w:f.x+f.w-best.x-pw,h:f.h});
   if(best.y>f.y)nf.push({x:f.x,y:f.y,w:f.w,h:best.y-f.y});
   if(best.y+ph<f.y+f.h)nf.push({x:f.x,y:best.y+ph,w:f.w,h:f.y+f.h-best.y-ph});}
  s.free=nf.filter((a,i)=>!nf.some((b,j)=>j!==i&&a.x>=b.x&&a.y>=b.y&&a.x+a.w<=b.x+b.w&&a.y+a.h<=b.y+b.h&&(j<i||a.w*a.h<b.w*b.h)));
 }
 return {slabs};}
function svg(s,L,Wd){const sc=1;let g='<svg viewBox="-2 -2 '+(L+4)+' '+(Wd+4)+'" role="img" aria-label="Slab cutting layout"><rect x="0" y="0" width="'+L+'" height="'+Wd+'" rx="2" fill="#efe7da" stroke="#b9a996"/><rect x="'+EDGE+'" y="'+EDGE+'" width="'+(L-2*EDGE)+'" height="'+(Wd-2*EDGE)+'" fill="none" stroke="#b9a996" stroke-dasharray="4 3"/>';
 for(const p of s.parts){const x=p.x+EDGE,y=p.y+EDGE;g+='<rect x="'+x+'" y="'+y+'" width="'+p.w+'" height="'+p.h+'" fill="#fff" stroke="#3d2f26" stroke-width=".8"/>';
  const fs=Math.max(6,Math.min(12,p.h/3.2,p.w/9));g+='<text x="'+(x+p.w/2)+'" y="'+(y+p.h/2)+'" font-size="'+fs+'" text-anchor="middle" dominant-baseline="middle" fill="#3d2f26" font-family="Figtree,Arial">'+(p.n||'Piece').replace(/[<&]/g,'')+' '+Math.round(p.r?p.h:p.w)+'×'+Math.round(p.r?p.w:p.h)+'</text>';}
 return g+'</svg>';}
document.getElementById('go').onclick=function(){
 const L=+document.getElementById('sl').value,Wd=+document.getElementById('sw').value,rot=document.getElementById('rot').checked;
 const UW=L-2*EDGE,UH=Wd-2*EDGE;const pcs=[];let area=0,bad=[];
 tb.querySelectorAll('tr').forEach(tr=>{const i=tr.querySelectorAll('input');const n=i[0].value.trim(),l=+i[1].value,w=+i[2].value,q=Math.max(1,Math.round(+i[3].value||1));
  if(!(l>0&&w>0))return;for(let k=0;k<q;k++){const fits=(l<=UW&&w<=UH)||(rot&&w<=UW&&l<=UH);if(!fits){bad.push(n||(l+'×'+w));continue;}pcs.push({n,w:l,h:w});area+=l*w;}});
 if(!(UW>0&&UH>0)){out.innerHTML='<p class="warn">Please enter a slab size larger than 20 × 20 cm.</p>';return;}
 pcs.sort((a,b)=>b.w*b.h-a.w*a.h||Math.max(b.w,b.h)-Math.max(a.w,a.h));
 const r=pack(pcs,UW,UH,rot);let h='';
 if(bad.length)h+='<p class="warn">Too large for one slab of this size: '+[...new Set(bad)].map(x=>x.replace(/[<&]/g,'')).join(', ')+'. These pieces need a joint, a larger slab or a different layout. Send us your drawing and we will plan the joints.</p>';
 const n=r.slabs?r.slabs.length:0;
 if(n){const sa=n*L*Wd;h+='<div class="result"><div><b>'+n+'</b><span>slab'+(n>1?'s':'')+' of '+L+' × '+Wd+' cm</span></div><div><b>'+(area/1e4).toFixed(2)+' m²</b><span>finished stone</span></div><div><b>'+(sa/1e4).toFixed(2)+' m²</b><span>slab area bought</span></div><div><b>'+Math.round(area/sa*100)+'%</b><span>of the slab used</span></div></div>';
  h+='<div class="slabs">'+r.slabs.map((s,i)=>'<figure>'+svg(s,L,Wd)+'<figcaption>Slab '+(i+1)+'. Dashed line: 10 cm edge margin</figcaption></figure>').join('')+'</div>';}
 else if(!bad.length)h+='<p class="warn">Add at least one piece with a length and width.</p>';
 out.innerHTML=h;out.scrollIntoView({behavior:'smooth',block:'start'});};
})();
'''


def slab_calculator():
    path = '/tools/slab-calculator'
    title = 'How Many Stone Slabs Do I Need? Slab Calculator | Marla Stone London'
    desc = 'Free slab calculator for marble, quartzite and granite: enter your worktop, vanity or wall pieces and see how many slabs to order.'
    faq_items = [
        ('Why does the calculator leave 10 cm around each slab?', 'Slab edges are often chipped, uneven or slightly out of square after quarrying and transport, so we do not plan finished pieces right up to the edge. The calculator keeps a 10 cm margin on every side and allows 4 mm for each saw cut.'),
        ('Should I let pieces rotate?', 'Only if the stone has no strong direction. In veined marble, vein-cut travertine or quartzite with movement, rotating a piece turns its veins the other way, so it will not match the pieces next to it. Leave rotation off for these stones.'),
        ('How big is a stone slab?', 'Slab sizes vary from block to block and quarry to quarry. Many marble, quartzite and granite slabs fall roughly between 270 and 340 cm long and 160 and 200 cm high. Use the size of the actual slab you are considering, or our default of 300 × 180 cm for a first estimate.'),
        ('Is this the final number of slabs to order?', 'It is an estimate. Bookmatched walls, vein-matched worktops, thick mitred edges and sink or hob cut-outs can change the count, and every slab has its own marks to work around. Send us your drawings and we will prepare a cut plan on the actual slabs.'),
    ]
    faq_html, faq_ld = P.faq('Slab calculator questions', faq_items)
    body = f'''<div class="calc">
<p class="lede">Enter the pieces from your drawing and the size of the slab. The calculator lays the pieces out on the slabs and shows how many you need to order, for marble, quartzite, granite, travertine or any natural stone.</p>
<div class="box"><h2>1. Your pieces (cm)</h2>
<table><thead><tr><th>Piece</th><th>Length</th><th>Width</th><th>Qty</th><th></th></tr></thead><tbody id="pcs"></tbody></table>
<button type="button" class="btn ghost" id="add">+ Add a piece</button></div>
<div class="box"><h2>2. Slab size (cm)</h2><div class="slabsize">
<div><label for="sl">Length</label><input type="number" id="sl" value="300" min="50"></div>
<div><label for="sw">Height</label><input type="number" id="sw" value="180" min="50"></div>
<label class="chk"><input type="checkbox" id="rot"> Pieces may be rotated (stone without a strong vein direction)</label></div>
<button type="button" class="btn" id="go">Calculate slabs</button></div>
<div id="out" aria-live="polite"></div>
<div class="prose"><h2>How the calculation works</h2>
<p>We do not plan finished pieces right up to the slab edge. The calculator keeps 10 cm unused on every side of each slab and allows 4 mm for every saw cut, then fits the largest pieces first and fills the gaps with the smaller ones. For veined stone it keeps every piece running the same way as the slab, so the veining stays in one direction.</p>
<p>The result is a first estimate for budgeting and slab selection. For an exact cut plan on real slabs, including joints, bookmatching and cut-outs, see our <a href="/services/stone-fabrication-london">stone fabrication service</a> or <a href="/contact">send us your drawings</a>. You can also browse <a href="/in-stock">slabs in stock</a> at our Great Amwell workshop.</p></div>
{faq_html}
<h2>Next steps</h2>
<p>See the <a href="/in-stock">slabs we hold in stock</a> with sizes and prices, read our guide to <a href="/guides/buying-natural-stone-slabs-london">buying natural stone slabs in London</a>, or send us your drawing for an exact cut plan from our <a href="/services/stone-fabrication-london">stone fabrication</a> workshop.</p>
</div>'''
    hero_html = P.hero('slab-calculator-hero.webp', 'slab-calculator-hero', 'Rosa Portogallo marble slab with a stone cutting plan marked out for worktop and vanity pieces, used for the Marla Stone slab calculator.', 'Stone Slab Calculator', 'How many marble, quartzite or granite slabs you need, with a cutting plan for each slab.')
    main = f'{hero_html}<main>{P.crumbs(("Slab calculator", path))}<style>{CALC_CSS}</style>{body}</main><script>{CALC_JS}</script>'
    ld = [P.crumb_ld(('Slab calculator', path)), faq_ld,
          {"@context": "https://schema.org", "@type": "WebApplication", "name": "Stone Slab Calculator", "url": "https://www.marlastone.co.uk" + path,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "description": desc,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
           "publisher": {"@id": "https://www.marlastone.co.uk/#business"}}]
    write(path, shell(path, title, desc, main, og_image=P.pic_url(P.FR + 'slab-calculator-hero.webp', 'slab-calculator-hero'), ld=ld))
    return path
