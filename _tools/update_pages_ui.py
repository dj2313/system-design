import os
import re

html_files = [f for f in os.listdir(".") if f.endswith(".html") and f != "index.html"]

font_replacements = [
    (r'font-size:\s*0\.45rem', 'font-size:0.75rem'),
    (r'font-size:\s*0\.5rem', 'font-size:0.8rem'),
    (r'font-size:\s*0\.52rem', 'font-size:0.85rem'),
    (r'font-size:\s*0\.55rem', 'font-size:0.85rem'),
    (r'font-size:\s*0\.58rem', 'font-size:0.9rem'),
    (r'font-size:\s*0\.6rem', 'font-size:0.95rem'),
    (r'font-size:\s*0\.62rem', 'font-size:0.95rem'),
    (r'font-size:\s*0\.65rem', 'font-size:1.0rem'),
    (r'font-size:\s*0\.72rem', 'font-size:1.05rem'),
    (r'font-size:\s*0\.75rem', 'font-size:1.1rem'),
    (r'font-size:\s*0\.78rem', 'font-size:1.15rem'),
    (r'font-size:\s*0\.8rem', 'font-size:1.2rem'),
    (r'font-size:\s*0\.85rem', 'font-size:1.25rem'),
    # Also catch them with quotes around styles just in case
    (r'"0\.55rem"', '"0.85rem"'),
]

new_font_link = '<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Inter:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">'
old_font_link_regex = r'<link href="https://fonts.googleapis.com/css2\?family=Syne[^>]+>'

for filename in html_files:
    with open(filename, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Update Inline Font Sizes for Diagram Visibility
    for old, new in font_replacements:
        html = re.sub(old, new, html)

    # 2. Update Fonts Link
    html = re.sub(old_font_link_regex, new_font_link, html)

    # 3. Add universal Inter font to body and scale up section titles inline (if style.css doesn't override)
    # We will just inject a <style> block in the head to ensure the modern UI matches index.html
    style_injection = """<style>
  body, p { font-family: 'Inter', sans-serif; }
  .sec-title { font-family: 'Syne', sans-serif; font-size: 2.8rem; color: var(--cream); margin-bottom: 1rem; }
  .sec-desc { font-size: 1.15rem; line-height: 1.7; color: var(--muted); max-width: 700px; font-weight: 300; font-family: 'Inter', sans-serif;}
  .diag-card { border-radius: 16px; background: linear-gradient(145deg, var(--bg3) 0%, var(--bg) 100%); border: 1px solid var(--border2); box-shadow: 0 10px 30px rgba(0,0,0,0.2); }
  .diag-card::before { font-family: 'Inter', sans-serif; font-weight: 600; font-size: 0.85rem; top: -0.9rem; border-radius: 4px; border: 1px solid var(--border); }
  .node { border-radius: 8px; font-family: 'IBM Plex Mono', monospace; font-size: 0.95rem; }
  .node-label { font-size: 1.05rem !important; }
  .ab-card, .cb-state, .mq-queue, .ms-service { border-radius: 12px; }
  .ab-title, .cb-state-name { font-family: 'Syne', sans-serif; }
</style>
</head>"""
    
    # Only inject if not already there
    if ".sec-title { font-family: 'Syne'" not in html:
        html = html.replace("</head>", style_injection)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

print("Updated inline font sizes and applied Modern UI styles to all topic pages!")
