import re
import os

with open("system-design-visual.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Extract CSS
style_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
css = style_match.group(1) if style_match else ""

css += """
/* ── NEW MODULE GRID ── */
.grid-container {
  padding: 4rem 2.5rem;
  max-width: 1400px;
  margin: 0 auto;
}
.grid-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 1.5rem;
}
.topic-card {
  display: flex;
  flex-direction: column;
  padding: 2rem;
  border: 1px solid var(--border);
  background: var(--bg3);
  border-radius: 4px;
  text-decoration: none;
  color: inherit;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}
.topic-card:hover {
  border-color: var(--green);
  transform: translateY(-4px);
  box-shadow: 0 10px 30px rgba(0,255,136,0.1);
}
.topic-card h3 {
  font-family: 'Syne', sans-serif;
  color: var(--green);
  font-size: 1.4rem;
  margin-bottom: 0.8rem;
}
.topic-card p {
  color: var(--muted);
  font-size: 0.8rem;
  line-height: 1.5;
}
.topic-card::after {
  content: '→';
  position: absolute;
  bottom: 1.5rem;
  right: 1.5rem;
  color: var(--green);
  font-size: 1.2rem;
  opacity: 0;
  transform: translateX(-10px);
  transition: all 0.3s ease;
}
.topic-card:hover::after {
  opacity: 1;
  transform: translateX(0);
}
.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--green);
  text-decoration: none;
  font-size: 0.7rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 2rem;
  transition: color 0.2s;
}
.back-btn:hover {
  color: var(--cream);
}
.grid-eyebrow {
  font-size: 0.65rem; color: var(--green); letter-spacing: 0.3em;
  text-transform: uppercase; margin-bottom: 1.2rem;
  display: flex; align-items: center; gap: 0.8rem;
}
.grid-eyebrow::before { content: ''; width: 30px; height: 1px; background: var(--green); }
.grid-title {
  font-family: 'Syne', sans-serif; font-weight: 800;
  font-size: 2.2rem; margin-bottom: 3rem;
}
"""

with open("style.css", "w", encoding="utf-8") as f:
    f.write(css.strip())

# 2. Extract JS
script_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
js = script_match.group(1) if script_match else ""

with open("script.js", "w", encoding="utf-8") as f:
    f.write(js.strip())

# 3. Extract common head/nav/footer
head_top = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>System Design — Visual Atlas</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=IBM+Plex+Mono:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="cur"></div>
<div id="cur2"></div>
"""

nav = """<nav>
  <div class="nav-logo">
    <div class="nav-dot"></div>
    <a href="index.html" style="text-decoration:none; color:inherit; display:flex; align-items:center; gap:0.5rem;">SD<span> / Visual Atlas</span></a>
  </div>
  <ul class="nav-items">
    <li><a href="index.html">Course Index</a></li>
  </ul>
</nav>"""

footer_match = re.search(r'<div style="height:1px.*?></div>\s*<footer>.*?</footer>', content, re.DOTALL)
footer = footer_match.group(0) if footer_match else ""

tail = """
<script src="script.js"></script>
</body>
</html>
"""

# Extract Hero section
hero_match = re.search(r'<section class="hero">.*?</section>', content, re.DOTALL)
hero = hero_match.group(0) if hero_match else ""

# Regex to find all sections with id
sections = re.findall(r'<section id="([^"]+)">.*?</section>', content, re.DOTALL)
section_blocks = re.finditer(r'<section id="([^"]+)">(.*?)</section>', content, re.DOTALL)

topics = []
for match in section_blocks:
    sec_id = match.group(1)
    sec_content = match.group(2)
    
    # Extract Title and Desc from the section
    title_m = re.search(r'<h2 class="sec-title">(.*?)</h2>', sec_content)
    desc_m = re.search(r'<p class="sec-desc">(.*?)</p>', sec_content)
    
    # Strip HTML tags from title for the card
    raw_title = re.sub(r'<[^>]+>', '', title_m.group(1)) if title_m else sec_id.capitalize()
    # Handle the emphases nicely if we want, but stripped is fine.
    
    # Remove HTML from desc
    raw_desc = re.sub(r'<[^>]+>', '', desc_m.group(1)) if desc_m else ""
    # Truncate desc if needed
    if len(raw_desc) > 120:
        raw_desc = raw_desc[:117] + "..."
    
    # Generate filename
    filename = f"{sec_id}.html"
    if sec_id == "lb": filename = "load-balancer.html"
    elif sec_id == "ms": filename = "microservices.html"
    elif sec_id == "mq": filename = "message-queue.html"
    elif sec_id == "cb": filename = "circuit-breaker.html"
    
    topics.append({
        'id': sec_id,
        'filename': filename,
        'title': raw_title,
        'desc': raw_desc,
        'html': f'<section id="{sec_id}">\n<div class="grid-container" style="padding-bottom:0;"><a href="index.html" class="back-btn">← Back to Index</a></div>\n{sec_content}\n</section>'
    })

# Generate Index file
index_html = head_top + nav + hero + """
<div class="grid-container">
  <div class="grid-eyebrow">Module Library</div>
  <h2 class="grid-title">Explore Topics</h2>
  <div class="grid-cards">
"""

for t in topics:
    index_html += f"""
    <a href="{t['filename']}" class="topic-card reveal">
      <h3>{t['title']}</h3>
      <p>{t['desc']}</p>
    </a>
    """
    
index_html += """
  </div>
</div>
""" + footer + tail

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

# Generate individual topic files
for t in topics:
    page_html = head_top + nav + t['html'] + footer + tail
    with open(t['filename'], "w", encoding="utf-8") as f:
        f.write(page_html)

print("Split completed successfully.")
