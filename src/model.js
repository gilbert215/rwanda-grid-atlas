// Typical-day dispatch and DC power flow for Rwanda's transmission grid. Illustrative, not an operational model.
const RATE={110:110,220:250,0:93.8}, XKM={110:0.40/121,220:0.32/484}, XTR=0.12/0.938;
// Assumed demand shape by hour (share of the evening peak): evening about a quarter above daytime
const SHAPE=[.62,.60,.59,.59,.61,.67,.74,.78,.80,.81,.81,.81,.80,.79,.79,.79,.80,.84,.93,1,.99,.92,.80,.69];
const TECH={X:'Shared hydro',H:'Small hydro',R:'Large hydro',M:'Lake Kivu methane',P:'Peat',I:'Imports',S:'Solar',D:'Diesel and fuel oil'};
const sun=h=>Math.max(0,Math.sin(Math.PI*(h+.5-6)/12));
function makeModel(DATA){
  const keys=Object.keys(DATA.B), ix=Object.fromEntries(keys.map((k,i)=>[k,i]));
  function loads(kigali){
    const L=new Float64Array(keys.length), K=['Nyarugenge','Gasabo','Kicukiro'];
    const w=d=>d.pop*(d.t-d.o); let a=0,b=0;
    for(const d of DATA.D) K.includes(d.n)?a+=w(d):b+=w(d);
    for(const d of DATA.D){const s=K.includes(d.n)?kigali*w(d)/a:(1-kigali)*w(d)/b; for(const k of d.b)L[ix[k]]+=s/d.b.length}
    return L;
  }
  function components(edges){
    const c=new Int32Array(keys.length).fill(-1),adj=keys.map(()=>[]);let n=0;
    for(const e of edges){adj[ix[e.a]].push(ix[e.b]);adj[ix[e.b]].push(ix[e.a])}
    for(let i=0;i<keys.length;i++)if(c[i]<0){const q=[i];c[i]=n;while(q.length)for(const j of adj[q.pop()])if(c[j]<0){c[j]=n;q.push(j)}n++}
    return[c,n];
  }
  function dispatch(plants,need,h,hyd){ // merit order inside one connected area
    const g=plants.map(()=>0);let left=need;
    const cap=p=>p.t==='S'?p.i*.6*sun(h):'HRX'.includes(p.t)?p.a*hyd:p.a;
    const step=(ts,f,base=0)=>{const S=plants.map((p,i)=>ts.includes(p.t)?Math.max(0,cap(p)*f-(base?g[i]:0)):0),T=S.reduce((a,b)=>a+b,0),u=T?Math.min(1,left/T):0;S.forEach((s,i)=>g[i]+=s*u);left-=T*u};
    step('S',1);step('HX',1);step('M',1);step('P',.5);step('R',.5);step('R',1,1);step('PI',1,1);step('D',1);
    return{g,left:Math.max(0,left),cap:plants.reduce((s,p)=>s+cap(p),0)};
  }
  function solve(A,b){const n=b.length;
    for(let i=0;i<n;i++){let p=i;for(let r=i+1;r<n;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];
      for(let r=i+1;r<n;r++){const f=A[r][i]/A[i][i];if(f){for(let c=i;c<n;c++)A[r][c]-=f*A[i][c];b[r]-=f*b[i]}}}
    for(let i=n-1;i>=0;i--){for(let c=i+1;c<n;c++)b[i]-=A[i][c]*b[c];b[i]/=A[i][i]}return b}
  // o: {h, peak, hyd, kigali, line (edge index or -1), lines (more edge indexes), out:Set of plant names, extra:[plants]}
  function run(o){
    const edges=DATA.E.map((e,i)=>({...e,i})).filter(e=>e.i!==o.line&&!(o.lines&&o.lines.includes(e.i)));
    const plants=[...DATA.P,...(o.extra||[])].filter(p=>!(o.out&&o.out.has(p.n)));
    const D=o.peak*SHAPE[o.h],L=loads(o.kigali).map(x=>x*D),[comp,n]=components(edges);
    const inj=new Float64Array(keys.length),served=L.slice(),mix={},gen={};let short=0,cap=0;
    for(let c=0;c<n;c++){
      const ps=plants.filter(p=>comp[ix[p.b]]===c);let need=0;L.forEach((x,i)=>{if(comp[i]===c)need+=x});
      const r=dispatch(ps,need,o.h,o.hyd);short+=r.left;cap+=r.cap;const k=need?1-r.left/need:1;
      L.forEach((x,i)=>{if(comp[i]===c)served[i]=x*k});
      ps.forEach((p,i)=>{inj[ix[p.b]]+=r.g[i];gen[p.n]=r.g[i];mix[p.t]=(mix[p.t]||0)+r.g[i]});
    }
    served.forEach((x,i)=>inj[i]-=x);
    const flow=DATA.E.map(()=>0),th=new Float64Array(keys.length);
    const y=e=>e.v?e.c/(XKM[e.v]*Math.max(e.km,.1)):1/XTR;
    for(let c=0;c<n;c++){const ns=[];comp.forEach((x,i)=>{if(x===c)ns.push(i)});if(ns.length<2)continue;
      const m=ns.length-1,pos={};ns.forEach((x,i)=>pos[x]=i);const A=Array.from({length:m},()=>new Float64Array(m)),b=Array.from({length:m},(_,i)=>inj[ns[i+1]]/100);
      for(const e of edges){const i=ix[e.a],j=ix[e.b];if(comp[i]!==c)continue;const p=pos[i]-1,q=pos[j]-1,w=y(e);if(p>=0)A[p][p]+=w;if(q>=0)A[q][q]+=w;if(p>=0&&q>=0){A[p][q]-=w;A[q][p]-=w}}
      solve(A,b).forEach((t,i)=>th[ns[i+1]]=t)}
    for(const e of edges)flow[e.i]=(th[ix[e.a]]-th[ix[e.b]])*y(e)*100;
    const load=DATA.E.map((e,i)=>Math.abs(flow[i])/(RATE[e.v]*(e.v?e.c:1)));
    return{demand:D,short,cap,mix,gen,flow,load,served,L,inj,islands:n};
  }
  return{run,loads,keys,ix};
}
if(typeof module!=='undefined')module.exports={makeModel,SHAPE,TECH,RATE};
