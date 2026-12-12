import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
EMAIL = "visionentertainment2020@gmail.com"
YT_HANDLE = "https://www.youtube.com/@visionentertainment4507"
YT_CHANNEL = "https://www.youtube.com/channel/UCUMRvDa74KYAovuMM21_Iag"
IG_URL = "https://www.instagram.com/visionentertainment2020/"
GH_URL = "https://github.com/Birra3324"
VM_URL = "https://visionmusic.et/"
PLAY_URL = "https://play.google.com/apps/testing/com.visionmusic.app"
GUMGUME_URL = "https://www.youtube.com/watch?v=LK0J9Au84-o"
MARARTUU_URL = "https://www.youtube.com/watch?v=F1cfzTGxcCs"
ARSITTII_URL = "https://www.youtube.com/watch?v=-MMKD0SAitw"
TAGLINE = "Creative Production, AI Automation & Digital Technology"

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("ai-automation.html", "AI Automation"),
    ("software-development.html", "Software & APIs"),
    ("video-film-production.html", "Video & Film"),
    ("music-video-production.html", "Music Videos"),
    ("portfolio.html", "Portfolio"),
    ("case-studies.html", "Case Studies"),
    ("vision-music.html", "Vision Music"),
    ("contact.html", "Contact"),
]

ORG_SCHEMA = json.dumps({
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Vision Entertainment",
    "legalName": "Vision Entertainment LLC",
    "url": "https://www.visionentertainment.et/",
    "founder": {"@type": "Person", "name": "Birra Gemedi"},
    "foundingDate": "2020-01",
    "email": EMAIL,
    "sameAs": [YT_HANDLE, YT_CHANNEL, IG_URL, VM_URL, GH_URL]
})

def render_page(filename, title, desc, body_html):
    ac = ' aria-current="page"'
    nav_links = "".join(
        '<a href="%s"%s>%s</a>' % (href, ac if href == filename else "", label)
        for href, label in NAV
    )
    canon_path = "" if filename == "index.html" else filename
    canon = "https://www.visionentertainment.et/" + canon_path
    full_title = ("Vision Entertainment — " + title) if filename == "index.html" else (title + " | Vision Entertainment")
    schema_tag = ('<script type="application/ld+json">%s</script>' % ORG_SCHEMA) if filename == "index.html" else ""
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>""" + html.escape(full_title) + """</title>
  <meta name="description" content="""" + html.escape(desc) + """">
  <link rel="canonical" href="""" + canon + """">
  <meta name="theme-color" content="#0B0A0E">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <meta property="og:site_name" content="Vision Entertainment">
  <meta property="og:title" content="""" + html.escape(full_title) + """">
  <meta property="og:description" content="""" + html.escape(desc) + """">
  <meta property="og:type" content="website">
  <meta property="og:url" content="""" + canon + """">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
  """ + schema_tag + """
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="index.html">
        <span class="brand-mark" aria-hidden="true">VE</span>
        <span class="brand-text">Vision <span class="gold">Entertainment</span></span>
      </a>
      <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="site-nav" id="site-nav" aria-label="Primary navigation">""" + nav_links + """</nav>
    </div>
  </header>
  <main id="main" class="site-main">
""" + body_html + """
  </main>
  <footer class="site-footer">
    <div class="footer-inner">
      <div class="footer-col">
        <p class="footer-brand">Vision <span class="gold">Entertainment</span></p>
        <p class="muted">""" + TAGLINE + """</p>
        <p class="muted">Founded by Birra Gemedi &middot; Operating since 2020</p>
      </div>
      <div class="footer-col">
        <p class="footer-heading">Platforms &amp; Channels</p>
        <ul class="footer-list">
          <li><a href="""" + VM_URL + """" target="_blank" rel="noopener">Vision Music (visionmusic.et)</a></li>
          <li><a href="""" + YT_HANDLE + """" target="_blank" rel="noopener">YouTube (@visionentertainment4507)</a></li>
          <li><a href="""" + IG_URL + """" target="_blank" rel="noopener">Instagram (@visionentertainment2020)</a></li>
          <li><a href="""" + GH_URL + """" target="_blank" rel="noopener">Engineering Repositories (GitHub)</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <p class="footer-heading">Company &amp; Legal</p>
        <ul class="footer-list">
          <li><a href="about.html">About &amp; Leadership</a></li>
          <li><a href="portfolio.html">Portfolio</a></li>
          <li><a href="case-studies.html">Case Studies</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="privacy.html">Privacy Policy</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2020&ndash;2026 Vision Entertainment LLC. Contact: <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a></p>
    </div>
  </footer>
  <script>
    (function () {
      var btn = document.getElementById("menu-btn");
      var nav = document.getElementById("site-nav");
      if (btn && nav) {
        btn.addEventListener("click", function () {
          var open = nav.classList.toggle("is-open");
          btn.setAttribute("aria-expanded", open ? "true" : "false");
        });
      }
    })();
  </script>
</body>
</html>
"""

def cards(items):
    out = ['<div class="card-grid">']
    for item in items:
        kicker = ('<span class="kicker">%s</span>' % item["kicker"]) if item.get("kicker") else ""
        link = ('<p class="card-action"><a href="%s"%s>%s &rarr;</a></p>' % (item["href"], item.get("attrs", ""), item["cta"])) if item.get("href") else ""
        out.append('<article class="card">%s<h3>%s</h3><p>%s</p>%s</article>' % (kicker, item["title"], item["body"], link))
    out.append("</div>")
    return "\n".join(out)

EXT = ' target="_blank" rel="noopener"'
PAGES = {}

PAGES["index.html"] = (
    TAGLINE,
    "Vision Entertainment produces Oromo and Ethiopian music videos for 1.07M+ YouTube subscribers, operates Vision Music, and builds n8n AI automations and custom software.",
    """    <section class="hero">
      <p class="eyebrow">Vision Entertainment LLC &middot; Founded by Birra Gemedi</p>
      <h1>Creative Production, <span class="gold">AI Automation</span> &amp; Digital Technology</h1>
      <p class="lead">We produce cinema-grade music videos and visual stories for a YouTube audience of more than 1.07 million subscribers, operate the Vision Music streaming platform, and engineer reliable n8n workflows, AI agents, and API integrations.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="contact.html">Start a Project</a>
        <a class="btn btn-secondary" href="portfolio.html">Explore Portfolio</a>
        <a class="btn btn-secondary" href="vision-music.html">Vision Music Platform</a>
      </div>
      <div class="stat-bar" aria-label="Verified company milestones">
        <div class="stat"><strong>1.07M+</strong><span>YouTube Subscribers</span></div>
        <div class="stat"><strong>9.9M+</strong><span>Views on Flagship Release</span></div>
        <div class="stat"><strong>25,000+</strong><span>Cataloged Oromo Audio Tracks</span></div>
        <div class="stat"><strong>83+</strong><span>Audited Automation Workflows</span></div>
      </div>
    </section>
    <section class="section">
      <h2>Core Capabilities</h2>
      <p class="section-intro">One studio combining visual direction, streaming product engineering, and deterministic business automation.</p>"""
    + cards([
        {"kicker": "Production", "title": "Music Video Production", "body": "End-to-end production, directing, cinematography, editing, and DaVinci Resolve color grading for Oromo and Ethiopian artists.", "href": "music-video-production.html", "cta": "Music video services"},
        {"kicker": "Film & Brand", "title": "Video &amp; Film Production", "body": "Narrative visuals, location stories, artist documentaries, and broadcast-ready post-production workflows.", "href": "video-film-production.html", "cta": "Film & post-production"},
        {"kicker": "Automation", "title": "AI Automation &amp; Agents", "body": "n8n workflow orchestration, human-in-the-loop approval gates, execution receipts, and tool-calling operational agents.", "href": "ai-automation.html", "cta": "AI & n8n systems"},
        {"kicker": "Engineering", "title": "Software &amp; API Integration", "body": "Python/FastAPI microservices, REST webhooks, Flutter mobile and web applications, and Firebase/SQL backends.", "href": "software-development.html", "cta": "Software engineering"},
    ])
    + """    </section>
    <section class="section split-callout">
      <div>
        <span class="kicker">Owned Platform</span>
        <h2>Vision Music &mdash; Oromo &amp; Ethiopian Streaming</h2>
        <p>Built by Vision Entertainment with Flutter, Firebase, and Cloudflare delivery, Vision Music gives listeners curated playlists, synchronized lyrics, lock-screen playback, and mobile streaming tiers.</p>
        <p><a class="btn btn-primary" href="https://visionmusic.et/" target="_blank" rel="noopener">Listen on visionmusic.et</a> <a class="btn btn-secondary" href="case-studies.html">Read the Case Study</a></p>
      </div>
    </section>"""
)

PAGES["about.html"] = (
    "About",
    "About Vision Entertainment LLC and founder Birra Gemedi: creative production, Vision Music, and AI workflow engineering.",
    """    <section class="page-header">
      <p class="eyebrow">About the Company</p>
      <h1>Where Cultural Storytelling Meets <span class="gold">Systems Engineering</span></h1>
      <p class="lead">Founded in January 2020, Vision Entertainment builds durable media platforms, produces flagship Oromo music videos, and engineers practical AI and API automation systems.</p>
    </section>
    <section class="section">
      <h2>Our Story &amp; Mission</h2>
      <p>Vision Entertainment began with a clear commitment: elevate Oromo and Ethiopian music video production to cinema quality while building the digital infrastructure artists and listeners deserve. Over six years, our YouTube channel (<a href="https://www.youtube.com/@visionentertainment4507" target="_blank" rel="noopener">@visionentertainment4507</a>) has grown past <strong>1,069,000 subscribers</strong>, premiering works by leading artists across Ethiopia and the global diaspora.</p>
      <p>That production discipline led directly to software and automation engineering: cataloging more than 25,000 Afaan Oromo recordings, building the <a href="vision-music.html">Vision Music</a> mobile and web streaming platform, and creating multi-agent n8n operational workflows backed by human approval gates and deterministic verification receipts.</p>
    </section>
    <section class="section">
      <h2>Founder &amp; Technical Lead</h2>
      <article class="card">
        <span class="kicker">Leadership</span>
        <h3>Birra Gemedi</h3>
        <p><strong>Birra Gemedi</strong> holds a B.S. in Computer Science from Jimma University and leads both creative post-production and software architecture at Vision Entertainment LLC. His hands-on work spans directing, cinematography, DaVinci Resolve editing and color grading, FFmpeg media pipelines, Flutter/Firebase app development, Python/FastAPI backend services, and n8n AI agent orchestration.</p>
        <p>Languages: English, Afaan Oromo, and Amharic.</p>
      </article>
    </section>"""
)

PAGES["ai-automation.html"] = (
    "AI Automation & Agents",
    "Production n8n workflows, scoped AI agents, RAG assistants, and approval-gated business automation by Vision Entertainment.",
    """    <section class="page-header">
      <p class="eyebrow">AI Operations &amp; Orchestration</p>
      <h1>AI Automation &amp; <span class="gold">Scoped Agents</span></h1>
      <p class="lead">We build workflow automations where every external action is authenticated, idempotent, auditable, and gated by human approval when stakes are high.</p>
    </section>
    <section class="section">
      <h2>What We Architect</h2>"""
    + cards([
        {"kicker": "n8n Orchestration", "title": "Multi-System Workflow Pipelines", "body": "Event-driven webhooks and scheduled n8n pipelines connecting Gmail, Google Workspace, CRMs, Telegram, Slack, and SQL data tables with structured retry and error routing."},
        {"kicker": "Bounded Agents", "title": "Human-in-the-Loop AI Agents", "body": "OpenAI and Claude API integrations designed around explicit tool contracts, least-privilege credentials, approval queues, and verifiable completion receipts."},
        {"kicker": "Knowledge Systems", "title": "Hybrid RAG &amp; Intake Triage", "body": "Local and cloud retrieval assistants that cite exact source documents, score incoming leads or tickets, and fall back deterministically if a model provider is unavailable."},
        {"kicker": "Verification", "title": "Execution Auditing &amp; Replay Safety", "body": "Concurrency-safe idempotency keys and automated post-run verifiers proven across more than 13,500 audited workflow executions."},
    ])
    + """    </section>
    <section class="section">
      <h2>Open Reference Implementations</h2>
      <p>Explore our public engineering demonstrations on GitHub: <a href="https://github.com/Birra3324/ai-intake-demo" target="_blank" rel="noopener">AI Intake Automation</a>, <a href="https://github.com/Birra3324/customer-operations-agent" target="_blank" rel="noopener">Customer Operations Agent</a>, and <a href="https://github.com/Birra3324/company-rag-assistant" target="_blank" rel="noopener">Company Knowledge Assistant</a>.</p>
      <p><a class="btn btn-primary" href="contact.html">Scope an Automation Project</a></p>
    </section>"""
)

PAGES["software-development.html"] = (
    "Software Development & API Integration",
    "Custom Python/FastAPI services, Flutter mobile and web applications, REST webhook bridges, and database integrations.",
    """    <section class="page-header">
      <p class="eyebrow">Application &amp; Backend Engineering</p>
      <h1>Software Development &amp; <span class="gold">API Integration</span></h1>
      <p class="lead">Clean, tested applications and service bridges that move validated data reliably between user interfaces, cloud APIs, and operational databases.</p>
    </section>
    <section class="section">
      <h2>Engineering Capabilities</h2>"""
    + cards([
        {"kicker": "Backend APIs", "title": "Python &amp; FastAPI Services", "body": "Typed REST endpoints, webhook receivers, API-key and OAuth authentication, replay protection, SQL/Postgres persistence, and automated pytest suites."},
        {"kicker": "Mobile & Web", "title": "Flutter Cross-Platform Apps", "body": "Responsive audio, media, and consumer apps built on Flutter and Firebase — powering live streaming, search, authentication, and persistent playback state."},
        {"kicker": "Integrations", "title": "Third-Party API &amp; Webhook Bridges", "body": "Resilient connectors between payment, media, communication, and workflow platforms with dead-letter visibility and clear operator exception review."},
        {"kicker": "Media Pipelines", "title": "FFmpeg &amp; Catalog Tooling", "body": "Automated transcoding, multi-tier audio bitrate packaging (64 kbps mobile through high-bitrate Wi-Fi), loudness normalization, and metadata indexing."},
    ])
    + """      <p style="margin-top:24px"><a class="btn btn-primary" href="contact.html">Discuss Your Technical Stack</a></p>
    </section>"""
)

PAGES["video-film-production.html"] = (
    "Video & Film Production",
    "Directing, cinematography, DaVinci Resolve editing, color grading, and location documentary production.",
    """    <section class="page-header">
      <p class="eyebrow">Visual Storytelling</p>
      <h1>Video &amp; <span class="gold">Film Production</span></h1>
      <p class="lead">From location scouting and principal photography to precision editing and theatrical color grading in DaVinci Resolve.</p>
    </section>
    <section class="section">
      <h2>Production Disciplines</h2>"""
    + cards([
        {"kicker": "Pre-Production", "title": "Creative Direction &amp; Location Story", "body": "Treatment development, shot lists, cultural and regional location planning, and clear usage-rights agreements before cameras roll."},
        {"kicker": "Production", "title": "Cinematography &amp; Lighting", "body": "Cinema-camera capture, natural and shaped lighting setups, movement choreography, and multi-angle performance coverage."},
        {"kicker": "Post-Production", "title": "Editing &amp; DaVinci Resolve Color", "body": "Rhythm-locked editorial cuts, FFmpeg scene-detection assisted assembly, shot matching, and custom color pipelines delivered for 4K digital release."},
        {"kicker": "Brand & Documentary", "title": "Location &amp; Cultural Short Films", "body": "Behind-the-scenes stories and partner spotlights connecting regional hospitality, travel, and creative craft with an engaged global audience."},
    ])
    + """      <p style="margin-top:24px"><a class="btn btn-primary" href="contact.html">Book a Production Consultation</a></p>
    </section>"""
)

PAGES["music-video-production.html"] = (
    "Music Video Production",
    "Flagship Oromo and Ethiopian music video production, color grading, and YouTube premiere distribution for 1.07M+ subscribers.",
    """    <section class="page-header">
      <p class="eyebrow">1.07M+ Subscriber Premiere Network</p>
      <h1>Music Video <span class="gold">Production</span></h1>
      <p class="lead">Vision Entertainment produces, edits, color-grades, and premieres Oromo and Ethiopian music videos that reach millions of viewers worldwide.</p>
    </section>
    <section class="section">
      <h2>Featured Productions</h2>"""
    + cards([
        {"kicker": "9.9M+ Views", "title": "Andualem Gosa &mdash; Gumgume", "body": "Produced for Vision Entertainment's flagship YouTube channel, reaching nearly ten million views across Ethiopia and the diaspora.", "href": GUMGUME_URL, "cta": "Watch Gumgume on YouTube", "attrs": EXT},
        {"kicker": "Official Music Video", "title": "Shukri Jamal &mdash; Marartuu", "body": "Directed by Beka Gemedi, edited by Ashu Deco, and color graded in DaVinci Resolve by Birra Gemedi.", "href": MARARTUU_URL, "cta": "Watch Marartuu on YouTube", "attrs": EXT},
        {"kicker": "Channel Release", "title": "Bonsa Adem &mdash; ARSITTII", "body": "Official music video release presented on the Vision Entertainment YouTube network.", "href": ARSITTII_URL, "cta": "Watch ARSITTII on YouTube", "attrs": EXT},
    ])
    + """    </section>
    <section class="section">
      <h2>End-to-End Artist Workflow</h2>
      <p>We collaborate directly with artists on lyrics, visual treatment, location selection, beat-synchronized editorial pacing, loudness-checked audio mastering, and release packaging across YouTube and <a href="vision-music.html">Vision Music</a>.</p>
      <p><a class="btn btn-primary" href="contact.html">Plan Your Next Release</a> <a class="btn btn-secondary" href="https://www.youtube.com/@visionentertainment4507" target="_blank" rel="noopener">Visit YouTube Channel</a></p>
    </section>"""
)

PAGES["portfolio.html"] = (
    "Portfolio",
    "Selected creative productions, streaming software, and AI automation systems built by Vision Entertainment.",
    """    <section class="page-header">
      <p class="eyebrow">Selected Work</p>
      <h1>Creative &amp; Engineering <span class="gold">Portfolio</span></h1>
      <p class="lead">Verified releases across music video production, consumer streaming software, and open-source AI automation engineering.</p>
    </section>
    <section class="section">"""
    + cards([
        {"kicker": "Music Video · 9.9M+ Views", "title": "Gumgume &mdash; Andualem Gosa", "body": "Flagship Oromo music video production published on the Vision Entertainment YouTube network.", "href": GUMGUME_URL, "cta": "Watch on YouTube", "attrs": EXT},
        {"kicker": "Music Video · Color Grade", "title": "Marartuu &mdash; Shukri Jamal", "body": "Official Oromo music video; directed by Beka Gemedi, edited by Ashu Deco, color graded by Birra Gemedi.", "href": MARARTUU_URL, "cta": "Watch on YouTube", "attrs": EXT},
        {"kicker": "Streaming Platform", "title": "Vision Music (Web &amp; Mobile)", "body": "Flutter and Firebase streaming platform for Oromo and Ethiopian music, featuring Ali Birra, Hirphaa Gaanfuree, Yosan Getahun, Shukri Jamal, Davo, Asanti, Naaima Abdurahman, and Andualem Gosa.", "href": VM_URL, "cta": "Open visionmusic.et", "attrs": EXT},
        {"kicker": "FastAPI + n8n", "title": "AI Intake Automation", "body": "API-key authenticated intake service with schema validation, replay protection, SQL storage, optional LLM scoring, n8n webhook routing, and GitHub Actions CI.", "href": "https://github.com/Birra3324/ai-intake-demo", "cta": "View GitHub Repository", "attrs": EXT},
        {"kicker": "Agent Architecture", "title": "Customer Operations Agent", "body": "Tool-calling FastAPI agent for ticket triage across knowledge-base, CRM, and Slack adapters with structured human handoffs and offline pytest coverage.", "href": "https://github.com/Birra3324/customer-operations-agent", "cta": "View GitHub Repository", "attrs": EXT},
        {"kicker": "Hybrid Retrieval", "title": "Company Knowledge Assistant", "body": "Hybrid lexical + vector retrieval service returning source-cited extractive answers and an offline evaluation benchmark.", "href": "https://github.com/Birra3324/company-rag-assistant", "cta": "View GitHub Repository", "attrs": EXT},
    ])
    + "    </section>"
)

PAGES["case-studies.html"] = (
    "Case Studies",
    "Technical and creative case studies from Vision Entertainment: Vision Music streaming, n8n execution verification, and post-production pipelines.",
    """    <section class="page-header">
      <p class="eyebrow">Architecture &amp; Outcomes</p>
      <h1>Case <span class="gold">Studies</span></h1>
      <p class="lead">How we solve real media, mobile product, and workflow-reliability challenges.</p>
    </section>
    <section class="section">
      <article class="card case-study">
        <span class="kicker">Case Study 01 &middot; Streaming Product</span>
        <h2>Vision Music: Dedicated Streaming for Oromo &amp; Ethiopian Artists</h2>
        <p><strong>Challenge:</strong> Listeners across Ethiopia and the diaspora lacked a fast, mobile-friendly streaming home tailored to Oromo and Ethiopian catalogs, lyrics, and variable mobile bandwidth.</p>
        <p><strong>Architecture:</strong> Built a cross-platform Flutter application backed by Firebase authentication and data, Cloudflare DNS/CDN, and a lightweight web player at <a href="https://visionmusic.et/" target="_blank" rel="noopener">visionmusic.et</a>. Engineered adaptive audio quality tiers (including a phone-speaker-verified 64 kbps mobile tier plus Wi-Fi and download tiers) and loudness-matched blind remaster checks.</p>
        <p><strong>Current Status:</strong> Web player live at <code>visionmusic.et</code>; Android app (<code>com.visionmusic.app</code>) active in Google Play testing; iOS release in review workflow.</p>
      </article>
      <article class="card case-study">
        <span class="kicker">Case Study 02 &middot; Workflow Reliability</span>
        <h2>Master Hub: Auditing 13,509 Executions Across 83 n8n Workflows</h2>
        <p><strong>Challenge:</strong> HTTP 200 webhook responses in multi-agent automation can mask silent downstream drops, duplicate replays, or unbound approvals.</p>
        <p><strong>Architecture:</strong> Built a central n8n control plane with leased task dispatch, atomic idempotency keys, explicit owner-approval gates, and an independent execution-verification watchdog. Audited 13,509 historical runs across 83 workflows, manually traced end-to-end delivery across 14 representative pipelines, and validated deterministic verifier checks against 13 synthetic failure modes.</p>
        <p><strong>Outcome:</strong> Eliminated silent false-positive completions and separated zero-cost deterministic transport acknowledgments from paid LLM inference.</p>
      </article>
      <article class="card case-study">
        <span class="kicker">Case Study 03 &middot; Media Post-Production</span>
        <h2>Scaling a 1.07M-Subscriber Video &amp; 25,000-Track Audio Archive</h2>
        <p><strong>Challenge:</strong> High-volume music video post-production and historical audio preservation require repeatable color, editorial sync, and catalog hygiene.</p>
        <p><strong>Architecture:</strong> Combined DaVinci Resolve grading pipelines with custom FFmpeg scripts for automated scene detection, shot matching, and beat-aligned editorial cuts, while indexing more than 25,000 Afaan Oromo audio items.</p>
        <p><strong>Outcome:</strong> Consistent theatrical visual identity across major YouTube premieres including <em>Gumgume</em> (9.9M+ views) and <em>Marartuu</em>.</p>
      </article>
    </section>"""
)

PAGES["vision-music.html"] = (
    "Vision Music",
    "Vision Music is Vision Entertainment's streaming platform for Oromo and Ethiopian music on web and mobile.",
    """    <section class="page-header">
      <p class="eyebrow">Flagship Product &middot; visionmusic.et</p>
      <h1>Vision <span class="gold">Music</span></h1>
      <p class="lead">Oromo and Ethiopian music, beautifully played &mdash; featuring legendary classics and contemporary releases in one focused listening experience.</p>
    </section>
    <section class="section">"""
    + cards([
        {"kicker": "Web Player", "title": "Instant Browser Listening", "body": "Stream featured tracks from Ali Birra, Hirphaa Gaanfuree, Yosan Getahun, Shukri Jamal, Davo, Asanti, Naaima Abdurahman, and Andualem Gosa directly on the web.", "href": VM_URL, "cta": "Launch visionmusic.et", "attrs": EXT},
        {"kicker": "Mobile App", "title": "Android Testing on Google Play", "body": "Background and lock-screen playback controls, personal library, search, synchronized lyrics, shuffle/repeat, and Google Sign-In.", "href": PLAY_URL, "cta": "Join on Google Play", "attrs": EXT},
        {"kicker": "Trust & Privacy", "title": "Transparent User Controls", "body": "Dedicated privacy policy and self-service in-app or email account deletion workflows.", "href": "https://visionmusic.et/privacy.html", "cta": "Vision Music Privacy Policy", "attrs": EXT},
    ])
    + "    </section>"
)

PAGES["contact.html"] = (
    "Contact",
    "Contact Vision Entertainment for music video production, film projects, AI workflow automation, or custom software development.",
    """    <section class="page-header">
      <p class="eyebrow">Get in Touch</p>
      <h1>Start a <span class="gold">Conversation</span></h1>
      <p class="lead">Tell us about your production, automation workflow, or software integration. Every inquiry receives a direct human review.</p>
    </section>
    <section class="section contact-grid">
      <form id="contact-form" class="card contact-form" method="post" action="" data-endpoint="" novalidate>
        <h2>Project Inquiry</h2>
        <label for="c-name">Your Name <span aria-hidden="true">*</span></label>
        <input id="c-name" name="name" type="text" required maxlength="120" autocomplete="name">
        <label for="c-email">Email Address <span aria-hidden="true">*</span></label>
        <input id="c-email" name="email" type="email" required maxlength="160" autocomplete="email">
        <label for="c-service">Service Area</label>
        <select id="c-service" name="service">
          <option value="AI Automation & Agents">AI Automation &amp; n8n Workflows</option>
          <option value="Software & API Integration">Software Development &amp; API Integration</option>
          <option value="Music Video Production">Music Video Production</option>
          <option value="Video & Film Production">Video &amp; Film Production</option>
          <option value="Vision Music / Artist Inquiry">Vision Music / Artist Inquiry</option>
        </select>
        <label for="c-message">Project Details <span aria-hidden="true">*</span></label>
        <textarea id="c-message" name="message" rows="5" required maxlength="4000" placeholder="Timeline, goals, and any links or systems involved..."></textarea>
        <div class="hp-wrap" aria-hidden="true">
          <label for="c-company-url">Leave this field blank</label>
          <input id="c-company-url" name="company_url" type="text" tabindex="-1" autocomplete="off">
        </div>
        <button class="btn btn-primary" type="submit">Send Inquiry</button>
        <p id="form-status" class="form-status" role="status" aria-live="polite"></p>
      </form>
      <aside class="card contact-aside">
        <h2>Direct Channels</h2>
        <ul class="contact-list">
          <li><strong>Email:</strong> <a href="mailto:visionentertainment2020@gmail.com">visionentertainment2020@gmail.com</a></li>
          <li><strong>Vision Music:</strong> <a href="https://visionmusic.et/" target="_blank" rel="noopener">visionmusic.et</a></li>
          <li><strong>YouTube:</strong> <a href="https://www.youtube.com/@visionentertainment4507" target="_blank" rel="noopener">@visionentertainment4507</a></li>
          <li><strong>Instagram:</strong> <a href="https://www.instagram.com/visionentertainment2020/" target="_blank" rel="noopener">@visionentertainment2020</a></li>
        </ul>
        <h3>What Happens Next</h3>
        <p class="muted">We review project scope, confirm rights or technical requirements, and reply by email with clear next steps.</p>
      </aside>
    </section>
    <script>
      (function () {
        var form = document.getElementById("contact-form");
        var status = document.getElementById("form-status");
        if (!form) return;
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          var data = new FormData(form);
          if (data.get("company_url")) return;
          var name = (data.get("name") || "").toString().trim();
          var email = (data.get("email") || "").toString().trim();
          var service = (data.get("service") || "").toString().trim();
          var message = (data.get("message") || "").toString().trim();
          if (!name || !email || email.indexOf("@") < 1 || !message) {
            status.textContent = "Please enter your name, a valid email address, and project details.";
            return;
          }
          var endpoint = (form.getAttribute("data-endpoint") || "").trim();
          var reqId = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : ("req-" + Date.now());
          function openMailto() {
            var subject = "Vision Entertainment Inquiry: " + service;
            var body = message + "\\n\\n---\\nFrom: " + name + " <" + email + ">\\nRef: " + reqId;
            window.location.href = "mailto:visionentertainment2020@gmail.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
          }
          if (endpoint) {
            status.textContent = "Sending inquiry...";
            fetch(endpoint, {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ request_id: reqId, idempotency_key: "ve-contact-" + reqId, source: "visionentertainment.et/contact", name: name, email: email, service: service, message: message })
            }).then(function (r) {
              if (r.ok) { status.textContent = "Thank you — your inquiry was received (reference " + reqId.slice(0, 8) + ")."; }
              else { status.textContent = "Opening your email client to complete delivery..."; openMailto(); }
            }).catch(function () { status.textContent = "Opening your email client to complete delivery..."; openMailto(); });
          } else {
            status.textContent = "Opening your email client with your inquiry pre-filled...";
            openMailto();
          }
        });
      })();
    </script>"""
)

PAGES["privacy.html"] = (
    "Privacy Policy",
    "Privacy Policy for the Vision Entertainment corporate website (visionentertainment.et).",
    """    <section class="page-header">
      <p class="eyebrow">Legal &amp; Data Protection</p>
      <h1>Privacy <span class="gold">Policy</span></h1>
      <p class="lead">Effective date: December 11, 2026 &middot; Operator: Vision Entertainment LLC</p>
    </section>
    <section class="section legal-prose">
      <h2>1. Scope</h2>
      <p>This Privacy Policy applies to the Vision Entertainment corporate website at <code>visionentertainment.et</code>. Our streaming application, Vision Music, is governed by its dedicated product privacy policy at <a href="https://visionmusic.et/privacy.html">visionmusic.et/privacy.html</a>.</p>
      <h2>2. Information You Provide</h2>
      <p>When you contact us by email or through our inquiry form, we receive your name, email address, selected service topic, and message content. We use this information solely to evaluate and respond to your inquiry, provide requested services, and maintain business records.</p>
      <h2>3. Hosting, Security &amp; Cookies</h2>
      <p>This website is served as a static site over HTTPS. Standard web-hosting and DNS providers (such as GitHub Pages and Cloudflare) process routine connection metadata—including IP address, browser user-agent, and request timestamp—for content delivery, TLS security, and abuse prevention. We do not run third-party advertising networks or sell personal information.</p>
      <h2>4. Third-Party Links</h2>
      <p>Pages on this website link to external platforms where our work is published, including YouTube, Google Play, Instagram, and GitHub. Interactions on those external platforms are governed by their respective privacy policies.</p>
      <h2>5. Retention &amp; Your Rights</h2>
      <p>We retain business inquiries only as long as reasonably necessary to communicate with you and satisfy legal or accounting obligations. You may request access to, correction of, or deletion of your inquiry details at any time by emailing <a href="mailto:visionentertainment2020@gmail.com">visionentertainment2020@gmail.com</a>.</p>
    </section>"""
)

for fn, (title, desc, body) in PAGES.items():
    (ROOT / fn).write_text(render_page(fn, title, desc, body), encoding="utf-8")

(ROOT / "404.html").write_text(
    render_page("404.html", "Page Not Found", "The requested page could not be found on Vision Entertainment.",
    '    <section class="page-header"><p class="eyebrow">HTTP 404</p><h1>Page Not <span class="gold">Found</span></h1><p class="lead">The page you requested does not exist or has moved.</p><p><a class="btn btn-primary" href="index.html">Return to Home</a></p></section>'),
    encoding="utf-8"
)

(ROOT / "assets" / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0B0A0E"/><rect x="3" y="3" width="58" height="58" rx="11" fill="none" stroke="#E5A93C" stroke-width="2.5"/><text x="32" y="41" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="26" fill="#E5A93C">VE</text></svg>',
    encoding="utf-8"
)
(ROOT / ".nojekyll").write_text("", encoding="utf-8")
(ROOT / "ops" / "CNAME.production").write_text("www.visionentertainment.et\n", encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://www.visionentertainment.et/sitemap.xml\n", encoding="utf-8")
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join('  <url><loc>https://www.visionentertainment.et/%s</loc></url>' % ("" if fn == "index.html" else fn) for fn in PAGES)
    + "\n</urlset>\n",
    encoding="utf-8"
)
print("Generated", len(PAGES), "pages + 404.html")