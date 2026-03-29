import os
import re
import shutil

# --- 1. Rename acidbase.html to acid-base.html ---
if os.path.exists("acidbase.html"):
    os.rename("acidbase.html", "acid-base.html")

# --- 2. Update style.css for mobile cursors ---
with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

if "@media (pointer: coarse)" not in css:
    mobile_cursor_css = """
/* Disable custom cursor on touch devices */
@media (pointer: coarse) {
  #cur, #cur2 { display: none !important; }
  body { cursor: auto !important; }
  a, button, .node, .cb-state, .ab-card, .topic-card { cursor: pointer !important; }
}
"""
    with open("style.css", "a", encoding="utf-8") as f:
        f.write(mobile_cursor_css)

# --- 3. Update script.js to fix Scroll Spy ---
with open("script.js", "r", encoding="utf-8") as f:
    js = f.read()

old_scroll = """// Nav active link
const secs = document.querySelectorAll('section[id]');
window.addEventListener('scroll',()=>{
  let cur='';
  secs.forEach(s=>{ if(scrollY>=s.offsetTop-200) cur=s.id; });
  document.querySelectorAll('.nav-items a').forEach(a=>{
    a.style.color = a.getAttribute('href')==='#'+cur ? 'var(--green)' : '';
  });
});"""

new_scroll = """// Nav active link based on URL
const currentPath = window.location.pathname.split('/').pop() || 'index.html';
document.querySelectorAll('.nav-items a').forEach(a=>{
  if (a.getAttribute('href') === currentPath) {
    a.style.color = 'var(--green)';
  }
});"""

if old_scroll in js:
    js = js.replace(old_scroll, new_scroll)
    with open("script.js", "w", encoding="utf-8") as f:
        f.write(js)

# --- 4. Update HTML files for SEO and ARIA ---
html_files = [f for f in os.listdir(".") if f.endswith(".html")]

for filename in html_files:
    with open(filename, "r", encoding="utf-8") as f:
        html = f.read()
    
    # Fix broken acidbase.html link in index.html
    html = html.replace('href="acidbase.html"', 'href="acid-base.html"')
    
    # Try to extract the page's specific title and description
    title = "System Design — Visual Atlas"
    desc = "Educational platform with live animated diagrams of system design concepts."
    
    if filename != "index.html":
        title_match = re.search(r'<h2 class="sec-title">(.*?)</h2>', html, re.DOTALL)
        if title_match:
            title = re.sub(r'<[^>]+>', '', title_match.group(1)).replace('\n', ' ').strip()
        
        desc_match = re.search(r'<p class="sec-desc">(.*?)</p>', html, re.DOTALL)
        if desc_match:
            desc = re.sub(r'<[^>]+>', '', desc_match.group(1)).replace('\n', ' ').strip()
    
    # Prepare meta tags replacing the default title
    meta_tags = f"""<title>{title} | System Design</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">"""

    # Only replace if not already replaced
    if 'name="description"' not in html:
        html = html.replace('<title>System Design — Visual Atlas</title>', meta_tags)
        
    # Add ARIA labels to diagrams wrapper (diag-card)
    def add_aria(match):
        diag = match.group(0)
        title_attr = re.search(r'data-title="([^"]+)"', diag)
        aria_label = title_attr.group(1) if title_attr else "System Design Diagram"
        if "role=" not in diag:
            return diag.replace('class="diag-card', f'role="img" aria-label="{aria_label}" class="diag-card')
        return diag
        
    html = re.sub(r'<div class="diag-card[^>]*>', add_aria, html)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

# --- 5. Clean up Workspace ---
# Move to _tools
if not os.path.exists("_tools"):
    os.makedirs("_tools")

for file in ["split_site.py", "update_css.py", "system-design-visual.html"]:
    if os.path.exists(file):
        shutil.move(file, os.path.join("_tools", file))

print("Priority fixes applied successfully!")
