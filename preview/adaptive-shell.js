/* Shared by the adaptive screen mocks (screens-*-adaptive.html): sample data, the app shell, and the
   live window with its width slider. Each page calls adaptive({ init, pane, list, overlay, after, click, input, active, panes }):
   list replaces the club list, active is the selected place, panes names the 840+ layout for the slider, after runs on each redraw. */
const CLUBS=[
  {n:'Book Lovers',role:'owner',b:'The Remains of the Day',a:'Kazuo Ishiguro',c:8,y:2024,next:'Jan 14'},
  {n:'Sci-Fi Sundays',role:'admin',b:'Piranesi',a:'Susanna Clarke',c:5,y:2025,next:'Jan 24'},
  {n:'Babel Book Bar',role:'member',b:'Babel',a:'R. F. Kuang',c:12,y:2023,next:'Jan 30'}];
const PEOPLE=[['IG','primary','Ivan Garza (you)','@ivan'],['MR','hue-3','Maya Ruiz','@maya'],['DO','hue-6','Daniel Ortiz','@dani'],['PS','hue-9','Priya Shah','@priya'],['SK','hue-5','Sam Kim','@sam']];
const ic=(n,c='')=>`<span class="ic ${c}" style="--i:url(../assets/icons/ic_${n}.svg)"></span>`;
const ava=(i,h)=>`<div class="kluvs-avatar kluvs-avatar--${h}">${i}</div>`;
const role=r=>`<span class="kluvs-role-eyebrow kluvs-role-eyebrow--${r}">${r==='member'?'':'<span class="kluvs-role-eyebrow__dot"></span>'}${r}</span>`;
const cover='<div class="kluvs-book-cover kluvs-no-cover"></div>';

const navigation=(light,active)=>`<nav class="navi" aria-label="Main">
    <div class="brand"><img class="mark" src="../assets/kluvs-mark.svg" alt="Kluvs"/><img class="lockup" src="../assets/kluvs-lockup-${light?'dark':'light'}.svg" alt="Kluvs"/></div>
    ${[['club','Clubs'],['book','Books'],['profile','Me'],['settings','Settings']].map(([i,l])=>{
      /* Settings is in the rail and sidebar only; in the bottom bar it belongs to Me */
      const on=l===active,sub=l==='Me'&&active==='Settings';
      return `<div class="item ${on||sub?'on':''} ${sub?'sub':''} ${l==='Settings'?'gear':''}"><span class="pill">${ic(on||sub?i:i+'_outlined')}${sub?ic(i+'_outlined','un'):''}</span>${l}</div>`;}).join('')}
  </nav>`;
const clubList=s=>`<section class="list">
      <div class="list-bar"><span class="kluvs-eyebrow">Your clubs</span><button class="btn list-join">Join with code</button><button class="iconbtn list-add" aria-label="Add a club" aria-expanded="${!!s.menu}">${ic('add')}</button>
        ${s.menu?'<div class="menu"><button class="kluvs-eyebrow">New club</button><button class="kluvs-eyebrow">Join with code</button></div>':''}</div>
      <h2 class="list-title">Clubs</h2>
      ${CLUBS.map((k,i)=>`<button class="club ${i===s.club?'on':''}" data-club="${i}">${cover}<span class="main"><span class="l1"><span class="n">${k.n}</span>${role(k.role)}</span><span class="b">${k.b}</span><span class="m">${k.c} members · Next ${k.next}</span></span><span class="chev">${ic('chevron_right')}</span></button>`).join('')}
      <button class="fab" aria-label="New club">${ic('add')}</button>
    </section>`;

function adaptive({init,pane,list=clubList,overlay=()=>'',after=()=>{},click,input=()=>{},active='Clubs',panes='list and detail'}){
  document.getElementById('live-slot').innerHTML=`<div class="label">Live · drag the width</div>
  <div class="controls" style="margin-bottom:20px"><input id="w" type="range" min="360" max="1440" value="1024" aria-label="Window width"/><output id="out"></output><button id="surface">Light / dark</button></div>
  <div class="win" id="live" style="height:760px"></div>`;
  const draw=win=>{
    const s=win.state,keep=['.list','.detail','.shelf'].map(q=>[q,win.querySelector(q)?.scrollTop||0]);
    win.innerHTML=`<div class="app" data-view="${s.view}">${navigation(win.dataset.surface==='light',active)}<div class="panes">${list(s)}${pane(s,CLUBS[s.club])}</div></div>${overlay(s,CLUBS[s.club])}`;
    keep.forEach(([q,y])=>{const e=win.querySelector(q);if(e)e.scrollTop=y;});
    after(win);
  };
  const wins=document.querySelectorAll('.win');
  wins.forEach(win=>{
    win.state=init(win);
    win.addEventListener('click',e=>{
      const s=win.state,add=e.target.closest('.list-add'),had=s.menu;
      s.menu=!!add&&!had;
      if(add||click(s,e.target)!==false||had)draw(win);
    });
    win.addEventListener('input',e=>input(win,e.target));
    win.addEventListener('keydown',e=>{
      const hit=e.key==='Escape'?'[data-esc]':e.key==='Enter'&&(e.metaKey||e.ctrlKey)?'[data-submit]':null;
      if(hit)win.querySelector(hit)?.click();
    });
    draw(win);
  });
  const live=document.getElementById('live'),w=document.getElementById('w'),out=document.getElementById('out');
  const size=()=>{const v=+w.value;live.style.width=v+'px';
    const [range,nav]=v<600?['Under 600','bottom bar, one pane']:v<840?['600–839','rail, one pane']:v<1200?['840–1199','rail, '+panes]:['1200 and up','sidebar, '+panes];
    out.textContent=`${v}px · ${range} · ${nav}`;};
  w.oninput=size;size();
  document.getElementById('surface').onclick=()=>wins.forEach(x=>{x.dataset.surface=x.dataset.surface==='light'?'dark':'light';draw(x);});
}
