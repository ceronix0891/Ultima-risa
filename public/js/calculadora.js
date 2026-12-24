(function(){
  // Calculadora de tarifa por hora: todo ocurre en el navegador, no se envía nada.
  const f=document.getElementById('calc'), res=document.getElementById('resultado');
  if(!f||!res) return;
  const num=id=>{const v=parseFloat(String(f.elements[id].value).replace(',','.'));return isFinite(v)&&v>0?v:0;};
  const eur=n=>n.toLocaleString('es-ES',{style:'currency',currency:'EUR',useGrouping:'always'});
  const horas=(h,p,l)=>h*(Math.min(p,100)/100)*Math.max(0,52-l)/12;
  function pinta(lineas){res.textContent='';lineas.forEach(([cl,tx])=>{const p=document.createElement('p');if(cl)p.className=cl;p.textContent=tx;res.appendChild(p);});}
  function calcula(){
    const ganar=num('ganar'),cuota=num('cuota'),gastos=num('gastos'),h=num('horas'),pct=num('pct'),libres=num('libres');
    const base=ganar+cuota+gastos, hm=horas(h,pct,libres);
    if(base<=0){pinta([['','Rellena lo que quieres ganar, tu cuota y tus gastos, y aquí verás tu tarifa mínima por hora.']]);return;}
    if(hm<=0){pinta([['','Revisa las horas: con esos datos no sale ninguna hora facturable.']]);return;}
    const t=base/hm;
    pinta([
      ['grande',eur(t)+' por hora'],
      ['','Es tu tarifa mínima sin IVA y antes de IRPF. Tienes que ingresar '+eur(base)+' al mes y facturas unas '+String(Math.round(hm*10)/10).replace('.',',')+' horas.'],
      ['','Si vendes a un particular y se aplica el IVA general del 21 %, el precio final por hora sería '+eur(t*1.21)+'.'],
      ['','Con el mismo gasto, si facturaras el 40 % de tu tiempo sería '+eur(base/horas(h,40,libres))+'; el 60 %, '+eur(base/horas(h,60,libres))+'; el 80 %, '+eur(base/horas(h,80,libres))+'.']
    ]);
  }
  f.addEventListener('input',calcula);
  f.addEventListener('submit',e=>e.preventDefault());
  calcula();
})();
