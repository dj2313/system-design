import os
import re

# 1. Update style.css
css_addition = """
/* --- COPY PROTECTION & RESPONSIVENESS ADDITIONS --- */
body {
  -webkit-user-select: none !important;
  -moz-user-select: none !important;
  -ms-user-select: none !important;
  user-select: none !important;
  -webkit-touch-callout: none !important; /* iOS Safari */
}

/* Make sure text elements don't get selected */
h1, h2, h3, p, span, div, a {
  -webkit-user-select: none !important;
  user-select: none !important;
}

img, svg {
  -webkit-user-drag: none !important;
  user-drag: none !important;
  pointer-events: none !important;
  max-width: 100%;
}

.diag-card {
  overflow-x: auto; /* Allow diagrams to horizontally scroll on very tiny mobile screens instead of breaking layout */
  overflow-y: hidden;
  max-width: 100vw;
  /* hide scrollbar for clean look */
  -ms-overflow-style: none;
  scrollbar-width: none;
}
.diag-card::-webkit-scrollbar {
  display: none;
}

/* Extra Mobile Responsiveness */
@media (max-width: 480px) {
  .hero-h1 { font-size: 2.2rem !important; }
  .grid-cards { grid-template-columns: 1fr !important; }
  .analogy-grid { grid-template-columns: 1fr !important; }
  .two-col, .three-col, .ab-grid, .cb-states { grid-template-columns: 1fr !important; }
  .sec-title { font-size: 2.2rem !important; }
  section { padding: 3rem 1.2rem !important; }
}

/* Anti-screenshot blur container overlay */
body.blurred-for-protection {
  filter: blur(15px) grayscale(100%);
  opacity: 0.1;
  pointer-events: none;
}
/* Print media query to hide everything when attempting to print to PDF */
@media print {
  body { display: none !important; }
}
"""

with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

if "COPY PROTECTION" not in css:
    with open("style.css", "a", encoding="utf-8") as f:
        f.write(css_addition)


# 2. Update script.js
js_addition = """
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
"""

with open("script.js", "r", encoding="utf-8") as f:
    js_content = f.read()

if "ANTI-THEFT" not in js_content:
    with open("script.js", "a", encoding="utf-8") as f:
        f.write(js_addition)


# 3. Update index.html for strict layout responsiveness on small screens
with open("index.html", "r", encoding="utf-8") as f:
    index_html = f.read()

index_html = re.sub(r'minmax\(350px,\s*1fr\)', 'minmax(280px, 1fr)', index_html)
index_html = re.sub(r'minmax\(280px,\s*1fr\)', 'minmax(250px, 1fr)', index_html) # Update analogy grid as well just in case

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

print("Safeguards and full mobile responsiveness successfully injected!")
