{
const SKILLS={disc:'Discovery and stakeholders',proc:'Process',data:'Data and KPIs',req:'Requirements and stories',sol:'Solution and business case',del:'Delivery and change'};
// How far down each square picture is cropped, in %. Unlisted pictures keep their top edge.
const Y={'scope-creep':35,'go-live-eve':70,'lay-of-the-land':10,'kettles-on':10,'command-consensus':18,'nine-to-five':10,'first-90-days':10,'loose-threads':10,'the-ask':100,'change-garden':20,hired:72,'analysts-journey':50};
const $=i=>document.getElementById(i);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// All dates are plain calendar days, held as UTC midnight so no time zone can shift them.
const day=s=>new Date(s+'T00:00:00Z'),iso=d=>d.toISOString().slice(0,10),plus=(d,n)=>new Date(+d+n*864e5);
const fmt=(s,o)=>new Intl.DateTimeFormat('en-AU',{timeZone:'UTC',...o}).format(day(s));
const wd=d=>d.getUTCDay()||7;
const short=s=>fmt(s,{day:'numeric',month:'short'}),long=s=>fmt(s,{weekday:'long',day:'numeric',month:'long',year:'numeric'});
const today=new Intl.DateTimeFormat('en-CA',{timeZone:'Australia/Sydney'}).format(new Date());

let d=day(RELEASE.launch);
GAMES.forEach((g,i)=>{
 if(i>=RELEASE.launchGames)do d=plus(d,1);while(!RELEASE.days.includes(wd(d)));
 g.date=RELEASE.moved[g.id]||iso(d);g.out=OUT.includes(g.id);
});
GAMES.sort((a,b)=>a.date<b.date?-1:a.date>b.date?1:0);
// A Steam entry is the same game on the collection's date.
const PC=STEAM.games.map(id=>({...GAMES.find(g=>g.id===id),date:STEAM.date,out:false,pc:1}));
const months=[...new Set([...GAMES,...PC].map(g=>g.date.slice(0,7)))].sort();
const slug=m=>fmt(m+'-01',{month:'long'}).toLowerCase()+'-'+m.slice(0,4);
const upcoming=GAMES.find(g=>!g.out),last=GAMES[GAMES.length-1];
let view='month',month=(upcoming||last).date.slice(0,7);

$('skill').insertAdjacentHTML('beforeend',Object.entries(SKILLS).map(([k,n])=>`<option value="${k}">${n}</option>`).join(''));
const WORDS=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten'];
$('lede').textContent=`${GAMES.length} games that build business analysis skills. The first ${WORDS[RELEASE.launchGames].toLowerCase()} are planned for iPhone on ${fmt(RELEASE.launch,{day:'numeric',month:'long'})}, then ${(WORDS[RELEASE.days.length]||'').toLowerCase()} more every week. Six also come to PC in ${fmt(STEAM.date,{month:'long'})}.`;
const outN=OUT.length;
$('stats').innerHTML=[[GAMES.length,'games'],outN?[outN,'out now']:[short(RELEASE.launch),'first games'],[RELEASE.days.length+' a week','after launch'],outN&&upcoming?[short(upcoming.date),'next game']:[short(last.date),'50th game']].map(([a,b])=>`<div class="stat"><b>${a}</b><span>${b}</span></div>`).join('');

const pic=g=>`<span class="pic" style="--y:${Y[g.id]||0}%"><img src="covers/${g.id}.webp" alt="" loading="lazy"></span>`;
const formats=g=>['iPhone',...(STEAM.games.includes(g.id)?['PC on Steam']:[])];
const card=(g,when)=>`<button class="game" data-id="${g.id}">${when?`<span class="when">${fmt(g.date,{weekday:'short',day:'numeric',month:'short'})}</span>`:''}${pic(g)}<b>${esc(g.name)}</b><span class="k">${esc(g.kind)}</span>${when?`<span class="k">${g.pc?'PC on Steam':formats(g).join(', ')}</span>`:''}</button>`;
const shown=()=>({ios:GAMES,steam:PC}[$('format').value]||(view==='month'?[...GAMES,...PC]:GAMES)).filter(g=>(!$('skill').value||g.skills.includes($('skill').value))&&(!$('mode').value||($('mode').value==='team')===!!g.players));
const none='<div class="empty">No games match. Try another skill or player choice.</div>';

function drawMonth(list){
 const first=day(month+'-01'),start=plus(first,1-wd(first)),end=new Date(Date.UTC(first.getUTCFullYear(),first.getUTCMonth()+1,0));
 // Days of the week that have releases get the wide columns, so the pictures are large.
 const busy=new Set([...GAMES,...PC].filter(g=>g.date.startsWith(month)).map(g=>wd(day(g.date))));
 let h='';
 for(let i=1;i<=7;i++)h+=`<div class="dow">${['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][i-1]}</div>`;
 for(let x=start;x<=end||wd(x)!==1;x=plus(x,1)){
  const s=iso(x),out=!s.startsWith(month),gs=out?[]:list.filter(g=>g.date===s);
  h+=`<div class="day${out?' out':''}${s===today?' today':''}${gs.length?'':' none'}"><div class="num">${fmt(s,{weekday:'short'})} ${out?short(s):x.getUTCDate()}${gs.length>1?`<em>${gs.length} games${gs[0].pc?' on PC (Steam)':''}</em>`:''}</div>${gs.length?`<div class="games${gs.length>1?' many':''}">${gs.map(g=>card(g)).join('')}</div>`:''}</div>`;
 }
 const cols=[1,2,3,4,5,6,7].map(i=>busy.has(i)?'minmax(0,3.4fr)':'minmax(0,1fr)').join(' ');
 return (list.some(g=>g.date.startsWith(month))?'':none)+`<div class="grid" style="grid-template-columns:${cols}">${h}</div>`;
}
const drawGames=list=>months.map(m=>{const gs=list.filter(g=>g.date.startsWith(m));return gs.length?`<h2>${fmt(m+'-01',{month:'long',year:'numeric'})} <small>${gs.length} ${gs.length===1?'game':'games'}</small></h2><div class="wall">${gs.map(g=>card(g,1)).join('')}</div>`:''}).join('')||none;
const drawList=list=>list.length?`<table class="tbl"><thead><tr><th>Date</th><th>Picture</th><th>Game</th><th class="hm">Formats</th><th class="hm">Skill</th><th class="hm">Time to play</th><th class="hm">Players</th></tr></thead><tbody>${list.map(g=>`<tr><td>${fmt(g.date,{weekday:'short',day:'numeric',month:'short'})}</td><td>${pic(g)}</td><td><button data-id="${g.id}">${esc(g.name)}</button><small>${esc(g.tag)}</small></td><td class="hm">${g.pc?'PC on Steam':formats(g).join(', ')}</td><td class="hm">${skills(g)}</td><td class="hm">${esc(g.time)}</td><td class="hm">${g.players||'Solo'}</td></tr>`).join('')}</tbody></table>`:none;
const skills=g=>g.skills.length===6?'All six skills':g.skills.map(k=>SKILLS[k]).join(', ');

function draw(){
 const list=shown(),i=months.indexOf(month);
 document.querySelectorAll('#views button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===view));
 $('nav').hidden=view!=='month';
 $('month').textContent=fmt(month+'-01',{month:'long',year:'numeric'});
 $('prev').disabled=i<=0;$('next').disabled=i>=months.length-1;
 $('view').innerHTML={month:drawMonth,games:drawGames,list:drawList}[view](list);
}
// The address remembers the view, such as #june-2027 or #list, so it can be shared.
function route(){
 const h=location.hash.slice(1),m=months.find(x=>slug(x)===h);
 if(m){view='month';month=m}else if(h==='games'||h==='list')view=h;
 draw();
}
const go=h=>{if(location.hash==='#'+h)route();else location.hash=h};
$('views').onclick=e=>{const v=e.target.dataset.v;if(v)go(v==='month'?slug(month):v)};
$('prev').onclick=()=>go(slug(months[months.indexOf(month)-1]));
$('next').onclick=()=>go(slug(months[months.indexOf(month)+1]));
$('skill').onchange=$('mode').onchange=$('format').onchange=()=>{
 // Go to the month where the chosen format has games.
 const l=shown();if(view==='month'&&l.length&&!l.some(g=>g.date.startsWith(month)))month=l[0].date.slice(0,7);
 draw();
};
addEventListener('hashchange',route);

const dlg=$('dlg');
$('view').onclick=e=>{
 const b=e.target.closest('[data-id]');if(!b)return;
 const g=GAMES.find(x=>x.id===b.dataset.id);
 dlg.innerHTML=`<div class="dh"><div><span>${g.out?'Out since':'Planned for'} ${long(g.date)}</span><h2 id="dt">${esc(g.name)}</h2></div><button class="x" aria-label="Close">×</button></div><div class="db">${pic(g)}<div><p class="big">${esc(g.tag)}</p>${g.about===g.tag?'':`<p>${esc(g.about)}</p>`}<dl><dt>iPhone</dt><dd>${short(g.date)}</dd>${STEAM.games.includes(g.id)?`<dt>PC</dt><dd>${short(STEAM.date)}, in a collection on Steam</dd>`:''}<dt>Type</dt><dd>${esc(g.kind)}</dd><dt>Builds</dt><dd>${skills(g)}</dd><dt>Time</dt><dd>${esc(g.time)}</dd><dt>Players</dt><dd>${g.players||'Solo'}</dd></dl></div></div>`;
 dlg.showModal();
};
dlg.onclick=e=>{if(e.target===dlg||e.target.closest('.x'))dlg.close()};
route();
}
