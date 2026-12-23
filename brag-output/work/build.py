import re
W='/home/user/khandaq/web/'
t=open(W+'ru/index.html').read()
i=t.find('<symbol'); s=t.rfind('<svg',0,i); sprite=t[s:t.find('</svg>',t.rfind('</symbol>'))+6]
a=t.find('<div class="air-window"'); air=t[a:t.find('<figcaption>',a)]
pl=re.search(r'(?s)<ul class="hero-platforms">.*?</ul>',t).group(0)
shots=[('profile-dark','ID вместо номера'),('group-light','Группы'),('files-light','Файлы до 2 ГБ'),('calls-light','Видеозвонки'),('themes-light','Шесть тем')]
ph=''.join(f'<div class="ph"><div class="cap">{c}</div><div class="dev"><img src="/web/assets/shots/{n}-ru-800.webp"></div></div>' for n,c in shots)
open('page.html','w').write('''<!doctype html><html lang="ru" data-theme="light"><meta charset="utf-8">
<link rel="stylesheet" href="/web/assets/tokens.css"><link rel="stylesheet" href="/web/style.css">
<style>
*,*::before,*::after{transition:none!important;animation:none!important}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#edf3f1}
body{font-family:"IBM Plex Sans";color:#142321;position:relative}
.sc,.bg{position:absolute;inset:0;overflow:hidden}
.bg{pointer-events:none}
.h{font-weight:600;letter-spacing:-.035em;line-height:1.08;margin:0}
#A .lab{position:absolute;left:260px;top:330px;font-size:92px}
#A .fld{position:absolute;left:260px;top:470px;width:1400px;height:250px;border-radius:40px;background:#fff;box-shadow:0 30px 80px -40px #0f121847;display:flex;align-items:center;padding:0 64px;box-sizing:border-box;font-size:150px;font-weight:600;letter-spacing:-.035em;white-space:pre}
#car{width:8px;height:140px;background:#00675a;margin-left:10px;border-radius:4px}
#B{text-align:center}#B img{position:absolute;left:830px;top:150px;width:260px;border-radius:60px;box-shadow:0 40px 80px -30px #003e3899}
#B .n{position:absolute;left:0;right:0;top:440px;font-size:150px}#B .t{position:absolute;left:0;right:0;top:630px;font-size:62px;line-height:1.2}
#C .tx{position:absolute;left:130px;top:285px;width:860px}
#C .tx .h{font-size:82px}#C .tx p{font-size:42px;line-height:1.35;margin:30px 0 0;color:#2f4643}
#link{position:absolute;left:130px;top:700px;width:820px;height:170px;overflow:visible}
#C .air{position:absolute;left:1130px;top:50px;display:block;font-size:26.5px;width:auto;margin:0}
#C .air-window{height:37em;max-width:none}
#C .air .ic{flex:none}#C .kq-queue .kq-st{flex:none!important;width:1.15em!important;height:1.15em!important}#C .kq-queue .kq-st .ic{width:1.05em!important;height:1.05em!important}
#C .kq-hint{font-size:.8em!important}
#C .kq-queue-head{font-size:.8em;line-height:1.3}
#D .ph{position:absolute;top:215px;width:320px}
#D .cap{font-size:36px;font-weight:600;letter-spacing:-.02em;text-align:center;height:66px;white-space:nowrap}
#D .dev{border:9px solid #101614;border-radius:46px;overflow:hidden;background:#101614;box-shadow:0 40px 70px -35px #0f1218aa}
#D img{display:block;width:100%;border-radius:36px}
#D .top{position:absolute;left:0;right:0;top:92px;text-align:center;font-size:58px}
#E{color:#fff;text-align:center}#E .ic1{position:absolute;left:850px;top:130px;width:220px;border-radius:50px}
#E .n{position:absolute;left:0;right:0;top:385px;font-size:104px}#E .t{position:absolute;left:0;right:0;top:530px;font-size:50px;color:#dcebe7}
#E .u{position:absolute;left:660px;width:600px;top:635px;height:120px;line-height:120px;border-radius:32px;background:#fff;color:#00675a;font-size:68px;font-weight:600;letter-spacing:-.02em}
#E .hero-platforms{position:absolute;left:0;right:0;top:810px;display:flex;justify-content:center;gap:56px;margin:0;padding:0;list-style:none;font-size:34px;color:#fff}
#E .hero-platforms a{color:#fff;display:flex;gap:14px;align-items:center;text-decoration:none;font-size:34px}#E .hero-platforms .ic{width:36px;height:36px;color:#fff}

/* 9:16; the words stay in y 250-1536 and, in the lower half, out of the right 140 px */
.v .bg img{max-width:none!important}
.v,.v body{width:1080px;height:1920px}
.v #vista img{left:-1250px!important;top:930px!important;width:2560px!important;height:1100px!important}
.v #nv{left:-1250px!important;top:900px!important;width:2560px!important;height:1100px!important}
.v #night>img:first-child{width:1920px!important;height:1100px!important}
.v #veil{background:linear-gradient(180deg,#f0f8f5 0%,#f0f8f5ee 45%,#f0f8f500 80%)!important}
.v #A .lab{left:90px;top:640px;font-size:96px}.v #A .fld{left:80px;top:790px;width:920px;height:240px;padding:0 54px;font-size:150px}
.v #B img{left:390px;top:330px;width:300px;border-radius:68px}.v #B .n{top:655px;font-size:170px}.v #B .t{top:865px;font-size:56px}
.v #C .tx{left:90px;top:255px;width:930px}.v #C .tx .h{font-size:84px;white-space:nowrap}.v #C .tx .h br{display:none}.v #C .tx p{font-size:46px;margin-top:22px;width:860px}
.v #link{left:90px;top:520px;width:800px;height:166px}
.v #C .air{left:120px;top:690px;font-size:32px}.v #C .air-window{height:30.5em}
.v #D .ph{top:255px;left:0!important;width:1080px}.v #D .cap{font-size:92px;height:150px;letter-spacing:-.035em}
.v #D .dev{width:640px;margin:0 auto;border-width:14px;border-radius:84px}.v #D img{border-radius:68px}.v #D .top{display:none}
.v #E .ic1{left:415px;top:360px;width:250px}.v #E .n{top:645px;font-size:140px}.v #E .t{top:830px;font-size:52px;line-height:1.3}
.v #E .t span{display:block}.v #E .u{left:210px;width:660px;top:1030px;height:140px;line-height:140px;font-size:80px}
.v #E .hero-platforms{left:140px;right:140px;top:1240px;flex-wrap:wrap;gap:28px 48px}.v #E .hero-platforms a{font-size:40px}
</style>'''+sprite+'''
<div class="bg" id="sky" style="background:linear-gradient(175deg,#f3faf7 10%,#dcece8 86%)"></div>
<div class="bg" id="vista"><img src="/web/assets/art/alpine-light.svg" style="position:absolute;left:0;top:200px;width:1920px;height:900px"></div>
<div class="bg" id="veil" style="background:linear-gradient(90deg,#f0f8f5 0%,#f0f8f5ee 42%,#f0f8f500 66%)"></div>
<div class="bg" id="night" style="background:linear-gradient(180deg,#07131c,#12303a)"><img src="/web/assets/art/stars.svg" style="position:absolute;left:0;top:0;width:1920px;height:620px"><img id="nv" src="/web/assets/art/alpine-dark.svg" style="position:absolute;left:0;top:240px;width:1920px;height:860px"><div style="position:absolute;inset:0;background:radial-gradient(ellipse 50% 60% at 50% 52%,#07131ccc,#07131c00)"></div></div>
<div class="sc" id="A"><div class="h lab">Номер телефона</div><div class="fld"><span id="typ"></span><span id="car"></span></div></div>
<div class="sc" id="B"><img src="/brand/icon/Pine-1024.png"><div class="h n">Khandaq</div><div class="h t">Мессенджер без номера телефона<br>и без сервера сообщений</div></div>
<div class="sc" id="C"><div class="tx" id="t1"><div class="h">Амина не в сети.</div><p>Сообщения ждут на вашем устройстве.</p></div>
<div class="tx" id="t2"><div class="h">Появилась. <br>Ушли сами.</div><p>Прямо на её устройство, со сквозным шифрованием.</p></div>
<svg id="link" viewBox="0 0 820 170"><path id="gap" d="M70 60H750" stroke="#738481" stroke-width="7" stroke-dasharray="14 20" fill="none"/><path id="ln" d="M70 60H750" stroke="#0c9569" stroke-width="9" fill="none"/>
<circle id="c1" cx="40" cy="60" r="30"/><circle id="c2" cx="780" cy="60" r="27" stroke-width="7"/>
<circle id="p1" cy="60" r="17" fill="#fff" stroke="#0c9569" stroke-width="8"/><circle id="p2" cy="60" r="17" fill="#fff" stroke="#0c9569" stroke-width="8"/>
<g font-size="32" font-weight="600" fill="#142321"><text x="10" y="140">Вы</text><text x="810" y="140" text-anchor="end">Амина</text></g></svg>
<div class="air">'''+air+'''</div></div>
<div class="sc" id="D"><div class="h top">Android, iPhone, Windows, macOS, Linux</div>'''+ph+'''</div>
<div class="sc" id="E"><img class="ic1" src="/brand/icon/Pine-1024.png"><div class="h n">Khandaq</div><div class="t">Бесплатно и с открытым кодом. <span style="white-space:nowrap">37 языков.</span></div><div class="u">khandaq.org</div>'''+pl+'''</div>
<script>
const V=location.search=='?v',DL=V?180:140,ES=420+DL;if(V)document.documentElement.classList.add('v');const $=q=>document.querySelector(q),cl=(x)=>Math.max(0,Math.min(1,x)),p=(f,a,b)=>cl((f-a)/(b-a)),o=x=>1-Math.pow(1-x,4),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const show=(e,op,y=0,s=1,x=0)=>{e.style.opacity=op;e.style.transform=`translate(${x}px,${y}px) scale(${s})`};
const R={A:[0,80],B:[80,200],C:[200,420],D:[420,ES],E:[ES,ES+120]},OUT=8;
let fl;
function prep(){ // FLIP deltas, as in web/assets/site.js travel()
 $('#C').style.display='block';const b=$('[data-swap=delivered]>.is-before'),a=$('[data-swap=delivered]>.is-after');
 fl=[...b.querySelectorAll('[data-k]')].map(n=>{const t=a.querySelector(`[data-k=${n.dataset.k}]`),r=n.getBoundingClientRect(),q=t.getBoundingClientRect();return [n,q.left-r.left,q.top-r.top,t]});}
function mark(m,s){m.className='kq-st '+s}
window.seek=f=>{
 for(const k in R){const[a,b]=R[k];const e=$('#'+k);e.style.display=f>=a&&f<b?'block':'none';e.style.opacity=k=='E'?1:1-p(f,b-OUT,b-1)}
 // backgrounds
 const up=o(p(f,80,120)),dn=io(p(f,408,440));
 show($('#vista'),up*(1-dn),(1-up)*260+dn*300+ +150*(1-io(p(f,192,226)))-10*p(f,80,420),1.03);
 $('#veil').style.opacity=p(f,192,212)*(1-dn);
 $('#night').style.opacity=p(f,ES-3,ES+9); show($('#nv'),1,40*(1-o(p(f,ES-8,ES+120))));
 if(f<80){const s='+7 900 0';let t=f<34?s.slice(0,Math.min(8,4+Math.floor(f/7))):f<42?s.slice(0,Math.max(0,8-(f-33))):'';
  const y=$('#typ');if(f>=42){y.textContent='не нужен';y.style.color='#00675a';show(y,p(f,42,48),(1-o(p(f,42,54)))*50);y.style.display='inline-block';$('#car').style.display='none'}
  else{y.textContent=t;y.style.color='#142321';show(y,1);$('#car').style.display='block';$('#car').style.opacity=(f%20)<12?1:0}}
 if(f>=80&&f<200){const q=o(p(f,80,100));show($('#B img'),p(f,80,86),0,.7+.3*q);show($('#B .n'),p(f,90,98),(1-o(p(f,90,112)))*50);show($('#B .t'),p(f,100,110),(1-o(p(f,100,122)))*50)}
 if(f>=200&&f<420){
  const air=$('.air');show(air,p(f,200,208),(1-o(p(f,200,226)))*260);
  show($('#t1'),p(f,204,212)*(1-p(f,294,300)),(1-o(p(f,204,226)))*40);show($('#t2'),p(f,301,308),(1-o(p(f,301,322)))*40);
  show($('#link'),p(f,212,222));
  air.classList.toggle('is-reached',f>=300);air.classList.toggle('is-delivered',f>=380);
  const L=o(p(f,300,314));$('#ln').setAttribute('d',`M${750-680*L} 60H750`);$('#ln').style.opacity=f>=300?1:0;$('#gap').style.opacity=1-L;
  $('#c1').setAttribute('fill','#0c9569');$('#c2').setAttribute('fill',f>=300?'#0c9569':'#f0f8f5');$('#c2').setAttribute('stroke',f>=300?'#0c9569':'#738481');
  [[ '#p1',320],['#p2',340]].forEach(([q,s])=>{const v=io(p(f,s,s+20));$(q).setAttribute('cx',40+740*v);$(q).style.opacity=f>=s&&f<s+20?1:0});
  document.querySelectorAll('.kq-queue .kq-st').forEach((m,i)=>{const s=320+20*i;mark(m,f<s?'is-wait':f<s+10?'is-sending':f<s+20?'is-sent':'is-done')});
  const g=1-p(f,362,372);$('.kq-queue-ground').style.opacity=g;$('.kq-queue-head').style.opacity=g;
  const v=io(p(f,362,380));fl.forEach(([n,x,y])=>{n.style.transform=`translate(${x*v}px,${y*v}px)`});
 }
 if(f>=420&&f<ES){show($('#D .top'),p(f,422,430),(1-o(p(f,422,440)))*30);
  if(V)document.querySelectorAll('#D .ph').forEach((e,i)=>{const s=420+36*i,q=o(p(f,s,s+16)),z=i<4?io(p(f,s+30,s+40)):0;e.style.display=f>=s&&f<s+40?'block':'none';show(e,p(f,s,s+5)*(1-p(f,s+31,s+36)),0,1,(1-q)*500-z*500)});
  else document.querySelectorAll('#D .ph').forEach((e,i)=>{const s=420+20*i;e.style.left=(64+i*368)+'px';const q=o(p(f,s,s+22));show(e,p(f,s,s+6),(1-q)*320,1)})}
 if(f>=ES){const f0=f;f=f-ES+560;show($('.ic1'),p(f,564,570),0,.75+.25*o(p(f,564,582)));show($('#E .n'),p(f,568,576),(1-o(p(f,568,588)))*40);show($('#E .t'),p(f,576,584),(1-o(p(f,576,596)))*40);show($('#E .u'),p(f,580,588),(1-o(p(f,580,600)))*40);show($('#E .hero-platforms'),p(f,600,608),(1-o(p(f,600,620)))*30)}
};
window.ready=(async()=>{await document.fonts.load('600 40px "IBM Plex Sans"','Жa');await document.fonts.load('400 40px "IBM Plex Sans"','Жa');await document.fonts.load('500 40px "IBM Plex Sans"','Жa');await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));document.querySelectorAll('.sc').forEach(e=>e.style.display='none');prep();})();
</script></html>''')
