(function(){
  // visor de páginas de muestra
  const v=document.getElementById('visor'); const vi=v&&v.querySelector('img');
  document.querySelectorAll('.muestras img').forEach(im=>im.addEventListener('click',()=>{vi.src=im.src;vi.alt=im.alt;v.classList.add('abierto');}));
  v&&v.addEventListener('click',()=>v.classList.remove('abierto'));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&v)v.classList.remove('abierto');});
  // «¿En qué punto estás?»: los pasos pasan a ser pestañas
  document.querySelectorAll('[data-camino]').forEach(c=>{
    const tabs=[...c.querySelectorAll('.paso')], pan=[...c.querySelectorAll('.panel')];
    c.classList.add('activo'); c.querySelector('.pasos').setAttribute('role','tablist');
    const elige=(i,foco)=>{tabs.forEach((t,k)=>{const s=k===i;t.setAttribute('aria-selected',s);t.tabIndex=s?0:-1;pan[k].classList.toggle('visto',s);});if(foco)tabs[i].focus();};
    tabs.forEach((t,i)=>{
      t.setAttribute('role','tab'); t.setAttribute('aria-controls',pan[i].id);
      pan[i].setAttribute('role','tabpanel'); pan[i].setAttribute('aria-labelledby',t.id);
      t.addEventListener('click',e=>{e.preventDefault();elige(i);});
      t.addEventListener('keydown',e=>{const n=tabs.length,k={ArrowRight:(i+1)%n,ArrowLeft:(i+n-1)%n,Home:0,End:n-1}[e.key];
        if(k!==undefined){e.preventDefault();elige(k,true);} else if(e.key===' '){e.preventDefault();elige(i);}});
    });
    const h=pan.findIndex(p=>'#'+p.id===location.hash); elige(h<0?0:h);
  });
  // movimiento, solo si la persona no ha pedido reducirlo
  const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches, pila=document.querySelector('[data-pila]');
  if(pila&&!quieto&&matchMedia('(hover:hover)').matches){const z=pila.closest('.hero');
    z.addEventListener('pointermove',e=>{const b=z.getBoundingClientRect();pila.style.setProperty('--x',((e.clientX-b.left)/b.width-.5).toFixed(3));pila.style.setProperty('--y',((e.clientY-b.top)/b.height-.5).toFixed(3));});
    z.addEventListener('pointerleave',()=>{pila.style.setProperty('--x',0);pila.style.setProperty('--y',0);});}
  const esc=document.querySelector('.escena');
  if(esc&&!quieto&&'IntersectionObserver' in window){esc.classList.add('espera');
    new IntersectionObserver((v,o)=>{if(v[0].isIntersecting){esc.classList.remove('espera');o.disconnect();}},{threshold:.45}).observe(esc);}
})();
