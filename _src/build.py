import hashlib, os, re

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
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v=CSSV">
<script>document.documentElement.classList.remove('no-js');</script>
</head>
<body class="page-{key}">
<a class="skip" href="#main">Skip to content</a>
"""

LOGO = '<svg class="logo" viewBox="16 17 613 106" aria-hidden="true" focusable="false"><g transform="translate(26 16) scale(1)"><g transform="translate(48 54) scale(1.98)"><path fill="var(--logo-leaf)" transform="rotate(0) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/><path fill="var(--logo-leaf)" transform="rotate(60) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/><path fill="var(--logo-leaf)" transform="rotate(120) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/><path fill="var(--logo-leaf)" transform="rotate(180) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/><path fill="var(--logo-leaf)" transform="rotate(240) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/><path fill="var(--logo-leaf)" transform="rotate(300) translate(1 -1)" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/></g><g transform="translate(128 37) scale(1)"><g transform="translate(0 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 56V0H15V10C18 3 24 0 32 0H36V14H31C21 14 15 20 15 31V56Z"/></g><g transform="translate(37 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 28C0 11 11 -1 26 -1C34 -1 40 3 43 8V0H57V56H43V48C40 54 34 57 26 57C11 57 0 45 0 28ZM15 28C15 38 21 44 29 44C37 44 43 38 43 28C43 18 37 12 29 12C21 12 15 18 15 28Z"/></g><g transform="translate(103 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 0H15V56H0Z"/><path fill="var(--logo-leaf)" fill-rule="evenodd" d="M-1 -7v-5q0 -11 11 -11h6v5q0 11 -11 11z"/></g><g transform="translate(127 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 56V0H14.5V8C18 2 24 -1 32 -1C45 -1 53 8 53 22V56H38V25C38 16 34 12 27 12C20 12 15 17 15 26V56Z"/></g><g transform="translate(184 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M8 56V13H0V0H8V-3C8 -17 16 -23 30 -23H37V-10H31Q23 -10 23 -2V0H37V13H23V56Z"/></g><g transform="translate(222 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 28C0 11 12 -1 29.5 -1C47 -1 59 11 59 28C59 45 47 57 29.5 57C12 57 0 45 0 28ZM15 28C15 38 21 44 29.5 44C38 44 44 38 44 28C44 18 38 12 29.5 12C21 12 15 18 15 28Z"/></g><g transform="translate(288 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 56V0H15V10C18 3 24 0 32 0H36V14H31C21 14 15 20 15 31V56Z"/></g><g transform="translate(325 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M55.5 32H14.5C16 41 21 45 29 45C35 45 39 43 42 38L55 42C50 52 41 57 29 57C12 57 0 45 0 28C0 11 12 -1 28 -1C45 -1 56 10 56 27ZM14.5 22H41C40 15 35 11 28 11C21 11 16 15 14.5 22Z"/></g><g transform="translate(385 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M0 39L14 36C15 42 20 45 26 45Q35 45 35 40C35 35 30 35 21 33C8 30 2 26 2 16C2 6 11 -1 25 -1C38 -1 47 5 49 15L35 18C34 13 30 10.5 24.5 10.5C19 10.5 16.5 12.5 16.5 15.5C16.5 19 20 20 30 22C44 25 50 29 50 39C50 50 40 57 26 57C12 57 2 50 0 39Z"/></g><g transform="translate(437 0) scale(1)"><path fill="var(--logo-text)" fill-rule="evenodd" d="M9 -15H24V0H38V13H24V35Q24 43 32 43H38V56H29C15 56 9 50 9 37V13H0V0H9Z"/></g></g></g></svg>'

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
    <a class="brand" href="index.html" aria-label="Rainforest home">{LOGO}</a>
    <nav class="nav" aria-label="Main">
{links}
    </nav>
    <a class="label header-cta" href="contact.html">Start a<br>Conversation&nbsp;→</a>
    <button class="menu-toggle" type="button" data-menu-open aria-expanded="false" aria-controls="menu">Menu <span class="bars" aria-hidden="true"></span></button>
  </div>
</header>

<div class="menu" id="menu" aria-hidden="true" role="dialog" aria-label="Site menu">
  <div class="menu-top">
    <a class="brand" href="index.html" aria-label="Rainforest home">{LOGO}</a>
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
  <div class="foot-logo">""" + LOGO + """</div>
</footer>

<script src="script.js?v=JSV"></script>
</body>
</html>
"""

for fn in sorted(os.listdir(os.path.join(HERE, "pages"))):
    src = open(os.path.join(HERE, "pages", fn)).read()
    meta, body = src.split("\n---\n", 1)
    m = dict(re.findall(r"^(\w+):\s*(.*)$", meta, re.M))
    html = HEAD.format(title=m["title"], desc=m["desc"], key=fn[:-5]) + header(fn) + '\n<main id="main">\n' + body.strip() + "\n</main>\n" + FOOTER
    # version the css/js by content, so browsers never pair a new page with an old stylesheet
    for tag, name in (("CSSV", "styles.css"), ("JSV", "script.js")):
        html = html.replace("?v=" + tag, "?v=" + hashlib.md5(open(os.path.join(OUT, name), "rb").read()).hexdigest()[:8])
    open(os.path.join(OUT, fn), "w").write(html)
    print("wrote", fn)
