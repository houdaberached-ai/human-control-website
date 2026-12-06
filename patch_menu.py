import sys
f = sys.argv[1]; s = open(f).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)

css = '''
/* Button colours: Live demo = brand navy, Become a partner = brand ink */
.btn.btn-demo { background: linear-gradient(180deg, #33507f 0%, #25395e 100%); color: #fff; border-color: #25395e;
  box-shadow: 0 1px 0 rgba(255,255,255,.14) inset, 0 6px 16px -6px rgba(37, 57, 94, .55); }
.btn.btn-demo:hover { background: linear-gradient(180deg, #3b5b8f 0%, #2b4270 100%); color: #fff; border-color: #2b4270; transform: translateY(-1px); }
.btn.btn-partner { background: linear-gradient(180deg, #23262d 0%, #0b0b0d 100%); color: #fff; border-color: #0b0b0d;
  box-shadow: 0 1px 0 rgba(255,255,255,.10) inset, 0 6px 16px -6px rgba(11, 11, 13, .55); }
.btn.btn-partner:hover { background: linear-gradient(180deg, #2e323b 0%, #15161a 100%); color: #fff; border-color: #15161a; transform: translateY(-1px); }
.hero .btn.btn-partner, .band .btn.btn-partner, .site-footer .btn.btn-partner { border-color: rgba(255,255,255,.22); }
.hero .btn.btn-demo, .band .btn.btn-demo { border-color: rgba(169,188,226,.35); }

/* ---------- Mobile menu: full-height panel under the header ---------- */
.site-header .mobile-nav .wrap { height: auto; }
.menu-btn { position: relative; }
.menu-btn .ico-close { display: none; }
.site-header.open .menu-btn .ico-open { display: none; }
.site-header.open .menu-btn .ico-close { display: block; }
.site-header.open .menu-btn { background: var(--bg-2); border-color: var(--teal); color: var(--teal); }
@media (max-width: 1360px) {
  .site-header.open { background: #fff; backdrop-filter: none; -webkit-backdrop-filter: none; }
  .site-header.open .mobile-nav {
    display: block; position: fixed; left: 0; right: 0; top: var(--hb, 74px); bottom: 0; z-index: 49;
    background: #fff; border-top: 1px solid var(--line); overflow-y: auto; overscroll-behavior: contain;
    -webkit-overflow-scrolling: touch; animation: mnIn .22s ease-out;
  }
  .mobile-nav .wrap { padding-block: 12px calc(28px + env(safe-area-inset-bottom, 0px)); max-width: 640px; }
  .mobile-nav a:not(.btn) {
    display: flex; justify-content: space-between; align-items: center; padding: 17px 2px; font-size: 1.125rem; font-weight: 500;
    color: var(--fg); border-bottom: 1px solid var(--line);
  }
  .mobile-nav a:not(.btn)::after { content: ""; width: 8px; height: 8px; border-right: 1.6px solid var(--fg-3); border-top: 1.6px solid var(--fg-3); transform: rotate(45deg); margin-right: 4px; }
  .mobile-nav a:not(.btn):active { background: var(--bg-2); }
  .mobile-nav a[aria-current="page"] { color: var(--teal); }
  .mobile-nav a[aria-current="page"]::after { border-color: var(--teal); }
  .mobile-nav .mn-cta { display: grid; gap: 10px; margin-top: 24px; }
  .mobile-nav .mn-cta .btn { margin-top: 0; justify-content: center; padding-block: 15px; }
  .mobile-nav .mn-cta .btn-primary { order: -1; }
  html.menu-open { overflow: hidden; }
}
@keyframes mnIn { from { opacity: 0; transform: translateY(-8px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { .site-header.open .mobile-nav { animation: none; } }
'''
rep('</style>', css + '</style>')

# menu button: open + close icons
old_btn = '<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false"><svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 5h14M2 9h14M2 13h14"/></svg></button>'
rep(old_btn, '<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav"><svg class="ico-open" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 5h14M2 9h14M2 13h14"/></svg><svg class="ico-close" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14"/></svg></button>')

# group the three buttons at the bottom of the panel
i = s.index('<div class="mobile-nav"><div class="wrap">')
j = s.index('</div></div>', i)
block = s[i:j]
k = block.index('<a class="btn')
new_block = block[:k] + '<div class="mn-cta">' + block[k:] + '</div>'
new_block = new_block.replace('<div class="mobile-nav">', '<div class="mobile-nav" id="mobile-nav">', 1)
s = s[:i] + new_block + s[j:]

js = '''<script>
(function () {
  var header = document.querySelector(".site-header"), btn = header && header.querySelector(".menu-btn"), root = document.documentElement;
  if (!header || !btn) return;
  function place() { root.style.setProperty("--hb", Math.max(0, Math.round(header.getBoundingClientRect().bottom)) + "px"); }
  function sync() {
    var open = header.classList.contains("open");
    if (open) { place(); header.querySelector(".mobile-nav").style.setProperty("--hb", root.style.getPropertyValue("--hb")); }
    root.classList.toggle("menu-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  function close() { header.classList.remove("open"); sync(); }
  new MutationObserver(sync).observe(header, { attributes: true, attributeFilter: ["class"] });
  header.querySelectorAll(".mobile-nav a").forEach(function (a) { a.addEventListener("click", close); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && header.classList.contains("open")) { close(); btn.focus(); } });
  window.addEventListener("resize", function () { if (window.innerWidth > 1360) close(); else if (header.classList.contains("open")) place(); });
})();
</script>
</body>'''
rep('</body>', js)
open(f, 'w').write(s); print('ok')
