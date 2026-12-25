import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

NAV = [
    ("index.html", "Home", "Home"),
    ("approach.html", "Our Approach", "Our<br>Approach"),
    ("capabilities.html", "Our Craft", "Our<br>Craft"),
    ("b2c.html", "B2C", "B2C<br>Marketing"),
    ("b2b.html", "B2B", "B2B<br>Marketing"),
    ("work.html", "Our Work", "Our<br>Work"),
    ("about.html", "About", "About<br>Rainforest"),
    ("contact.html", "Contact", "Contact<br>Dubai"),
]

HEAD = """<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.remove('no-js');</script>
</head>
<body class="page-{key}">
<a class="skip" href="#main">Skip to content</a>
"""

def header(cur):
    links = "\n".join(
        f'      <a class="label" href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{two}</a>'
        for h, _, two in NAV[1:-1]
    )
    mlinks = "\n".join(
        f'    <a href="{h}"{" aria-current=\"page\"" if h == cur else ""}><small>0{i+1}</small>{name}</a>'
        for i, (h, name, _) in enumerate(NAV)
    )
    return f"""<header class="site-header" data-tone="dark">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Rainforest home"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><polygon points="32,5 55.4,18.5 55.4,45.5 32,59 8.6,45.5 8.6,18.5" fill="none" stroke="#ef4123" stroke-width="5" stroke-linejoin="round"/><path d="M26 22.5v22M26 32.5c0-6 4-10 11.5-10" fill="none" stroke="currentColor" stroke-width="5.2"/></svg><span class="wordmark">rainforest</span></a>
    <nav class="nav" aria-label="Main">
{links}
    </nav>
    <a class="label header-cta" href="contact.html">Start a<br>Conversation&nbsp;→</a>
    <button class="menu-toggle" type="button" data-menu-open aria-expanded="false" aria-controls="menu">Menu <span class="bars" aria-hidden="true"></span></button>
  </div>
</header>

<div class="menu" id="menu" aria-hidden="true" role="dialog" aria-label="Site menu">
  <div class="menu-top">
    <a class="brand" href="index.html"><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><polygon points="32,5 55.4,18.5 55.4,45.5 32,59 8.6,45.5 8.6,18.5" fill="none" stroke="#ef4123" stroke-width="5" stroke-linejoin="round"/><path d="M26 22.5v22M26 32.5c0-6 4-10 11.5-10" fill="none" stroke="currentColor" stroke-width="5.2"/></svg><span class="wordmark">rainforest</span></a>
    <button class="menu-close" type="button" data-menu-close>Close ✕</button>
  </div>
  <nav aria-label="Mobile">
{mlinks}
  </nav>
  <div class="menu-foot mono">
    <a href="mailto:manoj@rainforestme.com">manoj@rainforestme.com</a>
    <span>Dubai, UAE</span>
  </div>
</div>
"""

FOOTER = """
<footer class="site-footer">
  <div class="foot-grid">
    <div class="foot-intro">
      <p class="h-md">Complex marketing, made clear.</p>
      <p>Rainforest connects insight, strategy, content, media, technology and analytics to turn business objectives into measurable marketing action.</p>
    </div>
    <div class="foot-col">
      <h4>Explore</h4>
      <ul>
        <li><a href="approach.html">Our Approach</a></li>
        <li><a href="capabilities.html">Our Craft</a></li>
        <li><a href="b2c.html">B2C Marketing</a></li>
        <li><a href="b2b.html">B2B Marketing</a></li>
        <li><a href="work.html">Our Work</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <h4>Rainforest</h4>
      <ul>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="#">Privacy Policy</a></li>
        <li><a href="#">Cookie Policy</a></li>
      </ul>
    </div>
    <div class="foot-col wide">
      <h4>Contact</h4>
      <ul>
        <li><a href="mailto:manoj@rainforestme.com">manoj@rainforestme.com</a></li>
        <li>5th Floor, Al Naboodah Block E</li>
        <li>Al Shoala Building, Dubai, UAE</li>
      </ul>
    </div>
  </div>
  <div class="foot-bottom mono">
    <span>© <span data-year>2026</span> Rainforest</span>
    <span>Based in Dubai — Working across the region</span>
  </div>
  <div class="foot-word display" aria-hidden="true" data-fit>rainforest<span class="dot">.</span></div>
</footer>

<script src="script.js"></script>
</body>
</html>
"""

for fn in sorted(os.listdir(os.path.join(HERE, "pages"))):
    src = open(os.path.join(HERE, "pages", fn)).read()
    meta, body = src.split("\n---\n", 1)
    m = dict(re.findall(r"^(\w+):\s*(.*)$", meta, re.M))
    html = HEAD.format(title=m["title"], desc=m["desc"], key=fn[:-5]) + header(fn) + '\n<main id="main">\n' + body.strip() + "\n</main>\n" + FOOTER
    open(os.path.join(OUT, fn), "w").write(html)
    print("wrote", fn)
