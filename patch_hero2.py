import sys
f = sys.argv[1]; s = open(f).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)

# Home hero: keep the text + live fingerprint + the two bubbles, no photo
rep('<section class="hero">\n  <div class="wrap">', '<section class="hero hero-home">\n  <div class="wrap">')
rep('<div class="hero-art" aria-hidden="true">\n      <canvas data-fingerprint data-scan data-interactive data-rings="26"></canvas>',
    '<div class="hero-art" aria-hidden="true">\n      <span class="ha-orbit o1"></span><span class="ha-orbit o2"></span>\n      <canvas data-fingerprint data-scan data-interactive data-rings="26"></canvas>')

css = '''
/* ---------- Home hero (no photo): full screen, text left, live fingerprint right ---------- */
.hero-home { --hdr: 116px; display: flex; align-items: center; }
@media (min-width: 861px) and (min-aspect-ratio: 5/4) { .hero-home { min-height: max(600px, calc(100svh - var(--hdr))); } }
@media (min-width: 861px) and (max-aspect-ratio: 5/4) { .hero-home > .wrap { padding-block: 96px 104px; } }
.hero-home > .wrap { width: 100%; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: 48px; }
.hero-home .hero-art { max-width: 580px; justify-self: end; }
.hero-home .hero-art::before { inset: 4%; background: radial-gradient(circle, rgba(60, 188, 182, .26) 0%, rgba(37, 57, 94, .22) 45%, transparent 70%); }
.ha-orbit { position: absolute; border-radius: 50%; border: 1px solid rgba(169, 188, 226, .14); pointer-events: none; }
.ha-orbit.o1 { inset: -4%; }
.ha-orbit.o2 { inset: -12%; border-style: dashed; border-color: rgba(60, 188, 182, .16); animation: haSpin 60s linear infinite; }
@keyframes haSpin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .ha-orbit.o2 { animation: none; } }
.hero-home .chip-a { left: -6%; top: 10%; }
.hero-home .chip-b { right: -4%; bottom: 8%; }
@media (max-width: 1100px) { .hero-home .chip-a { left: 0; } .hero-home .chip-b { right: 0; } }
@media (max-width: 860px) {
  .hero-home { display: block; min-height: 0; }
  .hero-home > .wrap { grid-template-columns: minmax(0, 1fr); gap: 36px; }
  .hero-home .hero-art { justify-self: center; max-width: 400px; width: 88%; }
  .ha-orbit.o2 { inset: -7%; }
}
@media (max-width: 600px) {
  .hero-home > .wrap { padding-block: 48px 56px; gap: 28px; }
  .hero-home .hero-art { width: 84%; margin-top: 8px; }
  .hero-home .chip { font-size: .6875rem; padding: 9px 11px; }
  .hero-home .chip-a { left: -8%; top: 2%; }
  .hero-home .chip-b { right: -8%; bottom: 0; }
}
'''
rep('</style>', css + '</style>')

js = '''<script>
(function () {
  var hero = document.querySelector(".hero-home"); if (!hero) return;
  function hdr() { var h = document.querySelector(".site-header"); if (h) hero.style.setProperty("--hdr", Math.round(h.getBoundingClientRect().bottom + window.scrollY) + "px"); }
  hdr(); window.addEventListener("resize", hdr); document.addEventListener("click", function () { setTimeout(hdr, 30); });
})();
</script>
</body>'''
rep('</body>', js)
open(f, 'w').write(s); print('ok')
