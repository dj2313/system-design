// Cursor
const cur = document.getElementById('cur');
const cur2 = document.getElementById('cur2');
let mx=0,my=0,rx=0,ry=0;
document.addEventListener('mousemove',e=>{
  mx=e.clientX;my=e.clientY;
  cur.style.left=mx+'px';cur.style.top=my+'px';
});
(function animC(){
  rx+=(mx-rx)*0.1;ry+=(my-ry)*0.1;
  cur2.style.left=rx+'px';cur2.style.top=ry+'px';
  requestAnimationFrame(animC);
})();
document.querySelectorAll('a,button,.node,.cb-state,.ab-card').forEach(el=>{
  el.addEventListener('mouseenter',()=>{
    cur2.style.transform='translate(-50%,-50%) scale(2)';
    cur2.style.borderColor='rgba(0,255,136,0.8)';
  });
  el.addEventListener('mouseleave',()=>{
    cur2.style.transform='translate(-50%,-50%) scale(1)';
    cur2.style.borderColor='rgba(0,255,136,0.5)';
  });
});

// CDN animated packets
(function cdnAnim(){
  const map = document.getElementById('cdnMap');
  if(!map) return;
  const edges = [
    {x:'10%',y:'22%'},{x:'45%',y:'15%'},{x:'88%',y:'22%'},
    {x:'12%',y:'78%'},{x:'48%',y:'85%'},{x:'88%',y:'78%'}
  ];
  const colors = ['#00FF88','#4D9FFF','#FF6B35','#FFD166'];
  
  function spawnPkt(){
    const edge = edges[Math.floor(Math.random()*edges.length)];
    const color = colors[Math.floor(Math.random()*colors.length)];
    const pkt = document.createElement('div');
    pkt.style.cssText = `
      position:absolute;width:7px;height:7px;border-radius:50%;
      background:${color};box-shadow:0 0 8px ${color};
      left:50%;top:50%;transform:translate(-50%,-50%);
      transition:all 1.2s ease;pointer-events:none;z-index:10;
    `;
    map.appendChild(pkt);
    requestAnimationFrame(()=>{
      requestAnimationFrame(()=>{
        pkt.style.left = edge.x;
        pkt.style.top = edge.y;
        pkt.style.opacity = '0';
      });
    });
    setTimeout(()=>pkt.remove(), 1400);
  }
  
  setInterval(spawnPkt, 400);
})();

// Arch tab active nav highlighting
const archTabs = document.querySelectorAll('.arch-tab');
function showTab(id,el){
  document.querySelectorAll('.arch-panel').forEach(p=>p.classList.remove('active'));
  archTabs.forEach(t=>t.classList.remove('active'));
  const panel = document.getElementById('tab-'+id);
  if(panel) panel.classList.add('active');
  if(el) el.classList.add('active');
}

// Scroll reveal
const reveals = document.querySelectorAll('.reveal');
const obs = new IntersectionObserver(entries=>{
  entries.forEach(e=>{
    if(e.isIntersecting){
      e.target.classList.add('in');
      obs.unobserve(e.target);
    }
  });
},{threshold:0.08,rootMargin:'0px 0px -40px 0px'});
reveals.forEach(r=>obs.observe(r));

// Stagger children in grids
document.querySelectorAll('.two-col,.three-col,.ab-grid,.cb-states').forEach(grid=>{
  Array.from(grid.children).forEach((c,i)=>{
    c.style.transitionDelay = (i*0.1)+'s';
  });
});

// Nav active link based on URL
const currentPath = window.location.pathname.split('/').pop() || 'index.html';
document.querySelectorAll('.nav-items a').forEach(a=>{
  if (a.getAttribute('href') === currentPath) {
    a.style.color = 'var(--green)';
  }
});
// --- ANTI-THEFT / ANTI-COPY / ANTI-SCREENSHOT LOGIC ---
document.addEventListener('contextmenu', e => e.preventDefault()); // Block right click
document.addEventListener('selectstart', e => e.preventDefault()); // Block selection
document.addEventListener('dragstart', e => e.preventDefault()); // Block drag

document.addEventListener('keydown', e => {
  // Block F12, Ctrl+Shift+I, Ctrl+Shift+J, Ctrl+U (View Source), Ctrl+S (Save), Ctrl+P (Print), Ctrl+C (Copy)
  if (
    e.key === 'F12' ||
    (e.ctrlKey && e.shiftKey && (e.key === 'I' || e.key === 'J' || e.key === 'C')) ||
    (e.ctrlKey && (e.key === 'U' || e.key === 'S' || e.key === 'P' || e.key === 'C'))
  ) {
    e.preventDefault();
    return false;
  }
});

// Attempt to deter Print Screen API
document.addEventListener('keyup', e => {
  if (e.key === 'PrintScreen') {
    navigator.clipboard.writeText(''); // Clear clipboard
    alert('Screenshots and copying are disabled for this content.');
  }
});

// Blur screen when window loses focus (deters OS Snipping Tools / Cmd+Shift+4 if clicked away)
window.addEventListener('blur', () => {
    document.body.classList.add('blurred-for-protection');
});
window.addEventListener('focus', () => {
    document.body.classList.remove('blurred-for-protection');
});
