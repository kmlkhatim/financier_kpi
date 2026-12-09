/* charts.js – tous les graphiques du dashboard (Chart.js 4.4.1, bibliothèque locale vendor/chart.umd.js)
   drawChart(spec, canvas) : barres, courbes, aires, objectifs en pointillés, barres empilées et donut animés. */
function drawChart(c,cv){
const ctx=cv.getContext('2d'),by=c.by,gs=c.s.map(s=>grp(sel(K[s[0]].s,by==='Mois'),by)),
  ks=Object.keys(gs[0]).sort(),line=by==='Mois';
  if(c.kind==='doughnut'){charts.push(new Chart(ctx,{type:'doughnut',data:{labels:ks,datasets:[{data:ks.map(x=>+K[c.s[0][0]].f(gs[0][x]).toFixed(2)),backgroundColor:DP,borderColor:'#fff',borderWidth:3}]},
   options:{maintainAspectRatio:false,cutout:'62%',animation:{animateRotate:true,duration:1500},plugins:{legend:{position:'right',labels:{usePointStyle:true,boxWidth:8}}}}}));return}
  const ds=c.s.map((s,j)=>{const [k,ty,cl,lb]=s,q=K[k],data=ks.map(x=>+(ty==='goal'?(G(k,gs[j][x]||[])??0):q.f(gs[j][x]||[])).toFixed(2));
   if(ty==='goal')return{label:lb,data,type:'line',borderColor:'#1f2937',borderDash:[6,5],borderWidth:1.5,pointRadius:0};
   if(ty==='bar')return{label:lb,data,type:'bar',backgroundColor:cl,borderRadius:6};
   const gr=ctx.createLinearGradient(0,0,0,260);gr.addColorStop(0,cl+'88');gr.addColorStop(1,cl+'00');
   return{label:lb,data,type:'line',borderColor:cl,backgroundColor:ty==='area'?gr:cl,fill:ty==='area',tension:.4,borderWidth:3,pointRadius:4,pointBackgroundColor:'#fff',pointBorderWidth:2}});
  charts.push(new Chart(ctx,{type:'bar',data:{labels:line?ks.map(mL):ks,datasets:ds},
   options:{maintainAspectRatio:false,animation:{duration:1400,easing:'easeOutQuart',delay:q=>q.type==='data'?q.dataIndex*80:0},
    plugins:{legend:{position:'bottom',labels:{usePointStyle:true,boxWidth:8}}},scales:{x:{stacked:!!c.stack,grid:{display:false}},y:{stacked:!!c.stack,beginAtZero:ds.some(d=>d.type==='bar'),grid:{color:'#eef2ff'}}}}}))
}
