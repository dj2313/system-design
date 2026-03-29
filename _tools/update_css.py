import re

with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

replacements = [
    # General scaling up 
    (r'font-size:0\.62rem', r'font-size:0.85rem'),
    (r'font-size:0\.55rem', r'font-size:0.75rem'),
    (r'font-size:0\.58rem', r'font-size:0.8rem'),
    (r'font-size:0\.6rem', r'font-size:0.85rem'),
    (r'font-size:0\.65rem', r'font-size:0.9rem'),
    (r'font-size:0\.72rem', r'font-size:0.95rem'),
    (r'font-size:0\.78rem', r'font-size:1.05rem'),
    (r'font-size:0\.8rem', r'font-size:1.1rem'),
    (r'font-size:0\.52rem', r'font-size:0.7rem'),
    (r'font-size:0\.5rem', r'font-size:0.7rem'),
    
    # Packets
    (r'width:8px;height:8px', r'width:12px;height:12px'),
    (r'width:7px;height:7px', r'width:10px;height:10px'),
    (r'top:-3px', r'top:-5px'),
    (r'left:-3px', r'left:-5px'),
    (r'left:-4px', r'left:-6px'),
    
    # Specific elements
    (r'\.node\{([^}]+)padding:0\.5rem 0\.8rem;([^}]+)\}', r'.node{\1padding:0.8rem 1.2rem;\2}'),
    (r'\.hero-label\{([^}]+)margin-bottom:1\.2rem;', r'.hero-label{\1margin-bottom:1.5rem;'),
    (r'\.hero-sub\{([^}]+)max-width:500px;', r'.hero-sub{\1max-width:650px;'),
    
    (r'\.node .node-label\{([^}]+)margin-bottom:0\.15rem\}', r'.node .node-label{\1margin-bottom:0.4rem;font-size:1.0rem}'),
    (r'\.diag-card\{([^}]+)padding:2rem;', r'.diag-card{\1padding:3rem;'),
    (r'\.diag-card::before\{([^}]+)top:-0\.5rem;', r'.diag-card::before{\1top:-0.8rem;padding:0.2rem 0.8rem;font-weight:bold;'),
    
    # Wire sizes
    (r'height:2px', r'height:3px'),
    (r'width:2px;height:60px', r'width:3px;height:80px'),
    (r'width:1px;height:24px', r'width:2px;height:32px'),
    (r'width:1px;height:50px', r'width:2px;height:70px'),
    
    # CDN
    (r'width:60px;height:60px', r'width:80px;height:80px'),
    (r'width:44px;height:44px', r'width:60px;height:60px'),
]

for old, new in replacements:
    css = re.sub(old, new, css)

with open("style.css", "w", encoding="utf-8") as f:
    f.write(css)

print("CSS updated for larger, clearer UI!")
