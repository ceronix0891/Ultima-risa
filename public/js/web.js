(function(){
  // visor de páginas de muestra
  const v=document.getElementById('visor'); const vi=v&&v.querySelector('img');
  document.querySelectorAll('.muestras img').forEach(im=>im.addEventListener('click',()=>{vi.src=im.src;vi.alt=im.alt;v.classList.add('abierto');}));
  v&&v.addEventListener('click',()=>v.classList.remove('abierto'));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&v)v.classList.remove('abierto');});
  // compra: dos casillas obligatorias antes de pagar
  const d=document.getElementById('dlg-compra'); if(!d) return;
  const c1=d.querySelector('#ck-cond'), c2=d.querySelector('#ck-desist'), pagar=d.querySelector('#btn-pagar'), aviso=d.querySelector('#aviso-pago');
  let prod=null;
  const estado=()=>{pagar.disabled=!(c1.checked&&c2.checked);};
  c1.addEventListener('change',estado); c2.addEventListener('change',estado);
  document.querySelectorAll('[data-comprar]').forEach(b=>b.addEventListener('click',()=>{prod=b.dataset.comprar;c1.checked=c2.checked=false;estado();aviso.hidden=true;d.showModal();}));
  d.querySelector('#btn-cerrar').addEventListener('click',()=>d.close());
  pagar.addEventListener('click',()=>{const url=(window.PAGO||{})[prod]; if(url){location.href=url;} else {aviso.hidden=false;}});
})();
