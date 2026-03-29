import os
import re

html_files = [f for f in os.listdir(".") if f.endswith(".html")]

new_footer = """<footer>
  <div class="footer-brand" style="width: 100%; text-align: center; font-size: 1.1rem; color: var(--green); font-family: 'Syne', sans-serif;">System Design</div>
</footer>"""

for filename in html_files:
    with open(filename, "r", encoding="utf-8") as f:
        html = f.read()

    # Regex to find the entire <footer> block and replace it
    # We use re.DOTALL to match across multiple lines
    html = re.sub(r'<footer>.*?</footer>', new_footer, html, flags=re.DOTALL)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

print("Footer text replaced with 'System Design' across all files!")
