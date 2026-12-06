import sys, base64, re
f = sys.argv[1]; s = open(f).read()
WM = 'data:image/webp;base64,' + base64.b64encode(open('img/wm.webp', 'rb').read()).decode()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)

# light wordmark image in the header and the footer (keeps the accessible label)
m = re.search(r'(<header class="site-header">\s*<div class="wrap">\s*<a class="wordmark" href="#home" aria-label="Human Control, home">)(.*?)(</a>)', s, re.S)
assert m
s = s[:m.start(2)] + f'<img class="wm-img" src="{WM}" width="872" height="104" alt="">' + s[m.end(2):]
m = re.search(r'(<div class="ft-brand">\s*<a class="wordmark" href="#home" aria-label="Human Control, home">)(.*?)(</a>)', s, re.S)
assert m
s = s[:m.start(2)] + f'<img class="wm-img" src="{WM}" width="872" height="104" alt="">' + s[m.end(2):]

css = '''
/* =====================================================================
   Dark header: black bar that melts into the navy hero, contrasted buttons
   ===================================================================== */
:root { --hdr-bg: #05070c; }
.wm-img { display: block; height: 21px; width: auto; }
@media (min-width: 1361px) { .site-header .nav { gap: 20px; } }
.ft-brand .wm-img { height: 30px; }

.announce { background: linear-gradient(90deg, #05070c 0%, #0c1830 50%, #0a4a52 100%); border-bottom: 1px solid rgba(255,255,255,.06); }

.site-header, .site-header.open {
  background: #05070c; border-bottom: 1px solid transparent;
  backdrop-filter: none; -webkit-backdrop-filter: none;
  --fg: #f3f6fb; --fg-2: #b9c4d8; --line: rgba(255,255,255,.08); --line-2: rgba(255,255,255,.16); --bg-2: rgba(255,255,255,.06);
  color-scheme: dark;
}
.site-header .nav a { color: #aab6cc; }
.site-header .nav a:hover { color: #fff; }
.site-header .nav a[aria-current="page"] { color: #fff; border-bottom-color: var(--teal-l); }
.menu-btn { color: #e6ecf5; }
.menu-btn:hover, .site-header.open .menu-btn { background: rgba(255,255,255,.08); color: #fff; }

/* buttons on black */
.site-header .btn-demo { background: linear-gradient(180deg, #4a72b3 0%, #33558e 100%); border-color: #5a80bf; color: #fff;
  box-shadow: 0 1px 0 rgba(255,255,255,.18) inset, 0 8px 20px -10px rgba(74, 114, 179, .8); }
.site-header .btn-demo:hover { background: linear-gradient(180deg, #5682c6 0%, #3b60a0 100%); border-color: #6c90cc; }
.site-header .btn-partner { background: #fff; border-color: #fff; color: #05070c; box-shadow: 0 8px 20px -10px rgba(255,255,255,.35); }
.site-header .btn-partner:hover { background: #e9eef6; border-color: #e9eef6; color: #05070c; }
.site-header .btn-console { background: rgba(255,255,255,.04); border-color: rgba(255,255,255,.22); color: #f3f6fb; }
.site-header .btn-console .ico-user { color: #f3f6fb; }
.site-header .btn-console:hover { background: rgba(255,255,255,.1); border-color: var(--teal-l); color: #fff; }

/* mobile menu panel follows the dark header */
@media (max-width: 1360px) {
  .site-header.open .mobile-nav { background: #05070c; border-top: 1px solid rgba(255,255,255,.07); }
  .mobile-nav a:not(.btn) { color: #e6ecf5; border-bottom-color: rgba(255,255,255,.08); }
  .mobile-nav a:not(.btn)::after { border-color: #6f7c95; }
  .mobile-nav a:not(.btn):active { background: rgba(255,255,255,.05); }
  .mobile-nav a[aria-current="page"] { color: var(--teal-l); }
  .mobile-nav a[aria-current="page"]::after { border-color: var(--teal-l); }
  .mobile-nav .btn-partner { background: #fff; border-color: #fff; color: #05070c; }
  .mobile-nav .btn-demo { background: linear-gradient(180deg, #4a72b3 0%, #33558e 100%); border-color: #5a80bf; }
  .mobile-nav .mn-cta a[href^="https://platform"] { background: rgba(255,255,255,.04); border-color: rgba(255,255,255,.22); color: #f3f6fb; }
  .mobile-nav .mn-cta a[href^="https://platform"] .ico-user { color: #f3f6fb; }
}

html { background: #05070c; }
.site-header { transition: border-color .25s; }
.site-header.scrolled { border-bottom-color: rgba(255, 255, 255, .08); }
/* the same contrasted buttons on the dark hero and bands */
.hero .btn-demo, .band .btn-demo { background: linear-gradient(180deg, #4a72b3 0%, #33558e 100%); border-color: #5a80bf; color: #fff; box-shadow: 0 1px 0 rgba(255,255,255,.18) inset, 0 10px 24px -12px rgba(74,114,179,.9); }
.hero .btn-demo:hover, .band .btn-demo:hover { background: linear-gradient(180deg, #5682c6 0%, #3b60a0 100%); border-color: #6c90cc; }
.hero .btn-partner, .band .btn-partner { background: #fff; border-color: #fff; color: #05070c; box-shadow: 0 10px 24px -12px rgba(255,255,255,.35); }
.hero .btn-partner:hover, .band .btn-partner:hover { background: #e9eef6; border-color: #e9eef6; color: #05070c; }
/* heroes: no grid, black at the top (continuing the header) melting into the brand navy */
.hero::before { content: none; display: none; }
.hero {
  background:
    radial-gradient(900px 600px at 80% 55%, rgba(6, 128, 136, .26), transparent 62%),
    radial-gradient(800px 520px at 10% 100%, rgba(37, 57, 94, .55), transparent 65%),
    radial-gradient(600px 400px at 0% 120%, rgba(166, 114, 46, .10), transparent 60%),
    linear-gradient(180deg, #05070c 0%, #070d1a 18%, #0b1730 55%, #0f2040 100%);
}
.hero::after { background: linear-gradient(90deg, transparent, rgba(60,188,182,.35), rgba(213,154,76,.3), transparent); }
'''
rep('</style>', css + '</style>')
rep('</body>', '''<script>
(function () { var h = document.querySelector(".site-header"); if (!h) return;
  function f() { h.classList.toggle("scrolled", window.scrollY > 8); } f(); window.addEventListener("scroll", f, { passive: true }); })();
</script>
</body>''')
open(f, 'w').write(s); print('ok')
