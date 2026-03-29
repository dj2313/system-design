html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Demystifying System Design | Visual Atlas</title>
<meta name="description" content="A beginner-friendly visual guide to System Design. Learn how complex apps scale to millions using simple analogies and living diagrams.">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Inter:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<style>
  /* Landing Page Specific Overrides for a Clean, Modern UI */
  body, p { font-family: 'Inter', sans-serif; }
  .hero { min-height: 90vh; padding: 10rem 2.5rem 5rem; text-align: center; align-items: center; background: radial-gradient(circle at 50% 0%, rgba(0, 255, 136, 0.08) 0%, transparent 60%); }
  .hero-label { margin: 0 auto 1.5rem; justify-content: center; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem; background: rgba(0, 255, 136, 0.1); padding: 0.5rem 1rem; border-radius: 20px; border: 1px solid var(--border); }
  .hero-label::before { display: none; }
  .hero-h1 { font-family: 'Syne', sans-serif; font-size: clamp(3rem, 7vw, 5.5rem); line-height: 1.1; letter-spacing: -0.03em; margin-bottom: 1.5rem; color: var(--cream); }
  .hero-sub { font-size: 1.25rem; color: var(--muted); max-width: 700px; line-height: 1.6; font-weight: 300; margin: 0 auto 3rem; }
  
  /* Analogy Section */
  .concept-section { padding: 6rem 2.5rem; background: var(--bg2); border-top: 1px solid var(--border2); border-bottom: 1px solid var(--border2); text-align: center; }
  .concept-title { font-family: 'Syne', sans-serif; font-size: 2.8rem; margin-bottom: 1rem; color: var(--cream); }
  .concept-desc { color: var(--muted); max-width: 600px; margin: 0 auto 4rem; line-height: 1.6; font-size: 1.1rem; }
  
  .analogy-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 2rem; max-width: 1200px; margin: 0 auto; text-align: left; }
  .analogy-card { background: var(--bg3); border: 1px solid var(--border2); padding: 2.5rem; border-radius: 16px; position: relative; overflow: hidden; }
  .analogy-icon { font-size: 2.5rem; margin-bottom: 1.5rem; display: inline-block; padding: 1rem; background: rgba(255,255,255,0.03); border-radius: 12px; border: 1px solid var(--border2); }
  .analogy-card h3 { color: var(--cream); font-family: 'Syne', sans-serif; font-size: 1.5rem; margin-bottom: 0.5rem; }
  .analogy-card p { color: var(--muted); font-size: 1rem; line-height: 1.6; }
  
  /* Modern Module Grid */
  .grid-container { padding: 8rem 2.5rem; max-width: 1400px; margin: 0 auto; }
  .grid-header { text-align: center; margin-bottom: 4rem; }
  .grid-title { font-family: 'Syne', sans-serif; font-size: 3.5rem; color: var(--cream); margin-bottom: 1rem; }
  .grid-subtitle { color: var(--muted); font-size: 1.1rem; max-width: 600px; margin: 0 auto; }
  
  .grid-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); gap: 2rem; }
  .topic-card { padding: 2.5rem; border-radius: 20px; background: linear-gradient(145deg, var(--bg3) 0%, var(--bg) 100%); border: 1px solid var(--border2); transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); display: flex; flex-direction: column; }
  .topic-card:hover { border-color: var(--green); transform: translateY(-8px); box-shadow: 0 20px 40px rgba(0, 255, 136, 0.08); }
  
  .topic-badge { display: inline-block; padding: 0.4rem 0.8rem; border-radius: 20px; background: rgba(0, 255, 136, 0.1); color: var(--green); font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 1.5rem; font-family: 'IBM Plex Mono', monospace; align-self: flex-start; }
  .topic-card h3 { font-family: 'Syne', sans-serif; color: var(--cream); font-size: 1.8rem; margin-bottom: 1rem; }
  .topic-card p { color: var(--muted); font-size: 1.05rem; line-height: 1.6; font-weight: 300; flex-grow: 1; margin-bottom: 1.5rem; }
  
  .card-analogy { padding-top: 1.5rem; border-top: 1px solid var(--border2); font-size: 0.9rem; color: #8a8e9e; font-style: italic; line-height: 1.5; }
  .card-analogy strong { color: var(--green); font-style: normal; font-weight: 500; }
  
  .topic-card::after { content: 'Explore Module →'; position: static; opacity: 1; transform: none; color: var(--green); font-size: 0.9rem; font-weight: 500; font-family: 'Inter', sans-serif; margin-top: 1.5rem; transition: color 0.3s ease; }
  .topic-card:hover::after { color: var(--cream); }
</style>
</head>
<body>

<div id="cur"></div>
<div id="cur2"></div>

<nav>
  <div class="nav-logo">
    <div class="nav-dot"></div>
    <a href="index.html" style="text-decoration:none; color:inherit; display:flex; align-items:center; gap:0.5rem;">SD<span> / Visual Atlas</span></a>
  </div>
  <ul class="nav-items">
    <li><a href="#modules">Explore Modules</a></li>
  </ul>
</nav>

<!-- HERO SECTION -->
<section class="hero reveal">
  <div class="hero-label">Interactive Educational Guide</div>
  <h1 class="hero-h1">Demystifying<br><em>System Design</em></h1>
  <p class="hero-sub">Ever wonder how Netflix streams to millions simultaneously without crashing? We break down the complex engineering behind modern apps using living animations and simple analogies. <strong>No computer science degree required.</strong></p>
  <a href="#modules" style="display:inline-block; padding: 1.2rem 2.5rem; background: var(--green); color: var(--bg); text-decoration: none; font-weight: 600; border-radius: 30px; font-size: 1.1rem; transition: all 0.3s ease; box-shadow: 0 10px 20px rgba(0,255,136,0.2);">Start Exploring</a>
</section>

<!-- CONCEPT / ANALOGY SECTION -->
<section class="concept-section reveal">
  <h2 class="concept-title">Think of it like a <em>Restaurant</em></h2>
  <p class="concept-desc">Software architecture can sound intimidating, but it follows the exact same logical rules as a massive restaurant kitchen handling thousands of hungry customers.</p>
  
  <div class="analogy-grid">
    <div class="analogy-card">
      <div class="analogy-icon">🚦</div>
      <h3>The Host (Load Balancer)</h3>
      <p>When 500 people walk in, the host doesn't send them all to one waiter. They distribute the customers evenly so nobody gets overwhelmed.</p>
    </div>
    <div class="analogy-card">
      <div class="analogy-icon">🍱</div>
      <h3>The Display Case (Cache)</h3>
      <p>Instead of cooking common items from scratch every time (database query), keep ready-made items in a display case for instant delivery.</p>
    </div>
    <div class="analogy-card">
      <div class="analogy-icon">👨‍🍳</div>
      <h3>Prep Stations (Microservices)</h3>
      <p>Instead of one chef doing everything, you have a specialized dessert station, a grill station, and a fry station working independently.</p>
    </div>
  </div>
</section>

<!-- MODULES GRID (REDIRECTIONS) -->
<section id="modules" class="grid-container reveal">
  <div class="grid-header">
    <h2 class="grid-title">Course Modules</h2>
    <p class="grid-subtitle">Select a topic below to dive into the technical details and watch the live animated diagrams in action.</p>
  </div>
  
  <div class="grid-cards">
    
    <a href="load-balancer.html" class="topic-card">
      <span class="topic-badge">Module 01</span>
      <h3>Load Balancer</h3>
      <p>Discover how massive websites distribute incoming traffic across hundreds of servers simultaneously to prevent any single machine from crashing.</p>
      <div class="card-analogy"><strong>Analogy:</strong> A traffic cop directing cars equally among multiple highway toll booths.</div>
    </a>
    
    <a href="cache.html" class="topic-card">
      <span class="topic-badge">Module 02</span>
      <h3>Caching</h3>
      <p>Learn how applications store frequently accessed data in ultra-fast, temporary memory to deliver instant responses to users.</p>
      <div class="card-analogy"><strong>Analogy:</strong> Memorizing your friend's phone number instead of looking it up in the directory every time.</div>
    </a>
    
    <a href="microservices.html" class="topic-card">
      <span class="topic-badge">Module 03</span>
      <h3>Microservices</h3>
      <p>Explore how giant applications are broken down into small, independent "mini-apps" that communicate with each other over a network.</p>
      <div class="card-analogy"><strong>Analogy:</strong> A factory assembly line where specialized workers focus purely on one specific task.</div>
    </a>
    
    <a href="message-queue.html" class="topic-card">
      <span class="topic-badge">Module 04</span>
      <h3>Message Queues</h3>
      <p>See how systems safely buffer massive traffic spikes by placing pending tasks in an organized, asynchronous waiting line.</p>
      <div class="card-analogy"><strong>Analogy:</strong> Taking a ticket at the DMV and sitting down until your specific number is called.</div>
    </a>
    
    <a href="replication.html" class="topic-card">
      <span class="topic-badge">Module 05</span>
      <h3>Database Replication</h3>
      <p>Understand how databases constantly copy their information to backup servers in real-time, ensuring data is never lost and reads are fast.</p>
      <div class="card-analogy"><strong>Analogy:</strong> Having an assistant instantly photocopy every document you write into a secure backup cabinet.</div>
    </a>
    
    <a href="cap.html" class="topic-card">
      <span class="topic-badge">Module 06</span>
      <h3>CAP Theorem</h3>
      <p>Dive into the fundamental law of distributed systems: you must choose between perfectly accurate data or a system that always stays online.</p>
      <div class="card-analogy"><strong>Analogy:</strong> You can either give a fast guess right now, or wait 10 minutes to give the 100% correct answer.</div>
    </a>
    
    <a href="cdn.html" class="topic-card">
      <span class="topic-badge">Module 07</span>
      <h3>Global CDN</h3>
      <p>Learn how Content Delivery Networks store copies of images and videos geographically close to users for millisecond loading times worldwide.</p>
      <div class="card-analogy"><strong>Analogy:</strong> Amazon keeping items in a local neighborhood warehouse for same-day delivery instead of shipping from across the country.</div>
    </a>
    
    <a href="scaling.html" class="topic-card">
      <span class="topic-badge">Module 08</span>
      <h3>Horizontal Scaling</h3>
      <p>Watch how modern cloud applications intuitively shrink and grow their server fleets on-demand based on live incoming traffic.</p>
      <div class="card-analogy"><strong>Analogy:</strong> A grocery store opening up more cash registers dynamically when the checkout lines get too long.</div>
    </a>
    
    <a href="circuit-breaker.html" class="topic-card">
      <span class="topic-badge">Module 09</span>
      <h3>Circuit Breakers</h3>
      <p>Discover the safety mechanisms that immediately cut off traffic entirely to a failing service to prevent the failure from spreading globally.</p>
      <div class="card-analogy"><strong>Analogy:</strong> An electrical fuse blowing out entirely to stop your house from catching on fire.</div>
    </a>
    
    <a href="acid-base.html" class="topic-card">
      <span class="topic-badge">Module 10</span>
      <h3>ACID vs BASE</h3>
      <p>Compare the two major philosophies for storing data: strict financial accuracy (ACID) versus eventual correctness for high speed (BASE).</p>
      <div class="card-analogy"><strong>Analogy:</strong> A highly strict bank ledger vs. a fast-moving social media "Likes" counter.</div>
    </a>
    
    <a href="sharding.html" class="topic-card">
      <span class="topic-badge">Module 11</span>
      <h3>Data Sharding</h3>
      <p>See how companies physically chop their massive databases into smaller, manageable chunks spread across hundreds of different physical machines.</p>
      <div class="card-analogy"><strong>Analogy:</strong> Sorting a massive library by putting A-M books on floor 1, and N-Z books on floor 2.</div>
    </a>

  </div>
</section>

<div style="height:1px;background:linear-gradient(90deg,transparent,rgba(0,255,136,0.2),transparent)"></div>
<footer>
  <div class="footer-brand">SD / Visual Atlas</div>
  <div class="footer-meta">
    Demystifying Advanced Systems.<br>
    <span style="color:var(--muted2)">Designed for everyone.</span>
  </div>
</footer>

<script src="script.js"></script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
    
print("Successfully generated beginner-friendly highly visual responsive index.html")
