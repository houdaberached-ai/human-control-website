import sys
f = sys.argv[1]; s = open(f).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)

# ---------- Markup: replace the square hero art with the full scene ----------
old_art_start = s.index('<div class="hero-art" aria-hidden="true">')
old_art_end = s.index('</div>\n  </div>\n</section>', old_art_start)
art = s[old_art_start:old_art_end + len('</div>')]
chips = art[art.index('<div class="chip chip-a">'):art.rindex('</div>')]
scene = f'''<div class="hero-scene" aria-hidden="true">
      <img class="hs-head" src="hero-head-2x.webp" srcset="hero-head-1x.webp 650w, hero-head-2x.webp 1300w" sizes="(max-width: 860px) 1px, 46vw" width="1300" height="1560" alt="" draggable="false" fetchpriority="high">
      <img class="hs-hand" src="hero-hand-2x.webp" srcset="hero-hand-1x.webp 830w, hero-hand-2x.webp 1660w" sizes="(max-width: 860px) 94vw, 58vw" width="1660" height="1560" alt="" draggable="false" fetchpriority="high">
      <canvas class="hs-dust"></canvas>
      <svg class="hs-lines" viewBox="0 0 2960 1560" preserveAspectRatio="none"><g class="la"><path d="M1895 642 L1952 748"/><circle cx="1895" cy="642" r="6"/></g><g class="lb"><path d="M2430 1196 L2430 1240"/><circle cx="2430" cy="1196" r="6"/></g></svg>
      <span class="hs-tip"></span>
      <div class="hs-print"><canvas data-fingerprint data-scan data-interactive data-rings="26"></canvas></div>
      {chips}
    </div>'''
s = s[:old_art_start] + s[old_art_end + len('</div>'):]
# put the scene as a direct child of the section, behind the text
rep('<section class="hero">\n  <div class="wrap">', '<section class="hero hero-home">\n  ' + scene + '\n  <div class="hero-fade" aria-hidden="true"></div>\n  <div class="wrap">')

# ---------- CSS ----------
css = '''
/* ---------- Home hero scene: AI head, human hand, live fingerprint ---------- */
.hero-home { --px: 0; --py: 0; --hdr: 116px; min-height: max(620px, calc(100svh - var(--hdr))); display: flex; align-items: center; }
.hero-home > .wrap { width: 100%; grid-template-columns: minmax(0, 1fr); }
.hero-home .hero-copy { max-width: min(560px, 44vw); }
.hero-home .hero-copy::before { content: ""; position: absolute; inset: -60px -80px -60px -120px; z-index: -1; pointer-events: none;
  background: radial-gradient(closest-side, rgba(10, 20, 40, .78), rgba(10, 20, 40, .35) 70%, transparent); }
.hero-scene { position: absolute; right: 0; top: 50%; width: max(100%, calc(max(620px, 100svh - var(--hdr)) * 1.8974)); aspect-ratio: 2960 / 1560; z-index: 0; pointer-events: none; translate: 0 -50%; }
.hero-home .hero-fade { position: absolute; left: 0; right: 0; bottom: 0; height: 12%; z-index: 0; pointer-events: none; background: linear-gradient(180deg, transparent, rgba(10, 20, 40, .6)); }
.hero-scene > * { position: absolute; }
.hs-head { left: 0; top: 0; width: 43.92%; height: 100%; opacity: .42;
  -webkit-mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,.7) 18%, #000 45%, #000 80%, rgba(0,0,0,.6) 100%); mask-image: linear-gradient(90deg, transparent 0%, rgba(0,0,0,.7) 18%, #000 45%, #000 80%, rgba(0,0,0,.6) 100%);
  transform: translate3d(calc(var(--px) * -14px), calc(var(--py) * -10px), 0); animation: hsDrift 14s ease-in-out infinite alternate; }
.hs-hand { left: 43.92%; top: 0; width: 56.08%; height: 100%;
  transform: translate3d(calc(var(--px) * 8px), calc(var(--py) * 6px), 0); }
.hs-hand { animation: hsFloat 7s ease-in-out infinite; }
.hs-hand { -webkit-mask-image: linear-gradient(180deg, #000 78%, transparent 99%); mask-image: linear-gradient(180deg, #000 78%, transparent 99%); }
.hs-dust { inset: 0; width: 100%; height: 100%; }
.hs-head, .hs-hand { mix-blend-mode: screen; image-rendering: auto; backface-visibility: hidden; }
.hs-print { left: 82.1%; top: 48.1%; width: 30%; aspect-ratio: 1; transform: translate(-50%, -50%) translate3d(calc(var(--px) * 4px), calc(var(--py) * 4px), 0); }
.hs-print::before { content: ""; position: absolute; inset: 6%; border-radius: 50%; background: radial-gradient(circle, rgba(60, 188, 182, .22) 0%, rgba(37, 57, 94, .2) 45%, transparent 70%); filter: blur(8px); }
.hs-print canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
.hs-tip { left: 66.45%; top: 48.95%; width: 1.8%; aspect-ratio: 1; border-radius: 50%; transform: translate(-50%, -50%);
  background: radial-gradient(circle, rgba(255, 214, 150, .95) 0%, rgba(213, 154, 76, .55) 35%, transparent 70%); animation: hsPulse 2.4s ease-in-out infinite; }
.hero-scene .chip { z-index: 2; }
.hero-scene .chip-a { left: auto; top: auto; right: 36%; bottom: 59%; }
.hero-scene .chip-b { right: auto; bottom: auto; left: 82.1%; top: 79.6%; translate: -50% 0; white-space: nowrap; }
.hs-lines { inset: 0; width: 100%; height: 100%; overflow: visible; }
.hs-lines path { fill: none; stroke: rgba(127, 224, 216, .55); stroke-width: 2.4; stroke-dasharray: 6 8; vector-effect: non-scaling-stroke; animation: hsDash 1.6s linear infinite; }
.hs-lines circle { fill: #7fe0d8; }
@keyframes hsDash { to { stroke-dashoffset: -28; } }
@keyframes hsDrift { from { translate: 0 0; } to { translate: -10px 6px; } }
@keyframes hsFloat { 0%, 100% { translate: 0 0; } 50% { translate: 0 -6px; } }
@keyframes hsPulse { 0%, 100% { opacity: .55; scale: .8; } 50% { opacity: 1; scale: 1.25; } }
@media (prefers-reduced-motion: reduce) { .hs-head, .hs-hand, .hs-tip { animation: none; } }

@media (max-width: 1240px) {
}
@media (max-width: 860px), (max-aspect-ratio: 5/4) {
  .hero-home { display: flex; flex-direction: column; min-height: 0; }
  .hero-home .hero-scene { order: 2; }
  .hero-home .prompt .cursor { display: none; }
  .hero-home .hero-copy { max-width: none; }
  .hero-home .hero-copy::before { display: none; }
  .hero-home > .wrap { padding-bottom: 0; }
  .hero-scene { position: relative; right: auto; top: auto; translate: none; width: 167%; margin-left: -67%; margin-top: 8px; }
  .hero-home .hero-fade { display: none; }
  .hs-head { display: none; }
  .hero-scene .chip { font-size: .6875rem; padding: 9px 11px; }
}
@media (max-width: 600px) { .hero-scene .chip-a, .hs-lines .la { display: none; } }
@media (prefers-reduced-motion: reduce) { .hs-lines path { animation: none; } }
@media (min-width: 600px) and (max-aspect-ratio: 5/4) { .hero-scene { width: 140%; margin-left: -40%; } .hero-home .hero-copy { max-width: 640px; } }
'''
rep('</style>', css + '</style>')

# ---------- JS: parallax + particles ----------
js = '''<script>
(function () {
  var hero = document.querySelector(".hero-home"); if (!hero) return;
  var scene = hero.querySelector(".hero-scene"), cv = hero.querySelector(".hs-dust"), ctx = cv.getContext("2d");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function hdr() { var h = document.querySelector(".site-header"); if (h) hero.style.setProperty("--hdr", Math.round(h.getBoundingClientRect().bottom + window.scrollY) + "px"); }
  hdr(); window.addEventListener("resize", hdr); document.addEventListener("click", function () { setTimeout(hdr, 30); });
  var fine = window.matchMedia && window.matchMedia("(pointer: fine)").matches;
  if (fine && !reduce) hero.addEventListener("pointermove", function (e) {
    var r = hero.getBoundingClientRect();
    hero.style.setProperty("--px", ((e.clientX - r.left) / r.width - .5).toFixed(3));
    hero.style.setProperty("--py", ((e.clientY - r.top) / r.height - .5).toFixed(3));
  });
  hero.addEventListener("pointerleave", function () { hero.style.setProperty("--px", 0); hero.style.setProperty("--py", 0); });
  if (reduce) return;
  var W = 0, H = 0, dpr = 1, parts = [], sparks = [], running = false, last = 0;
  var TIP = [0.6645, 0.4895], PRINT = [0.821, 0.481];
  var headVisible = true;
  function size() {
    var r = scene.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = cv.width = Math.max(1, Math.round(r.width * dpr)); H = cv.height = Math.max(1, Math.round(r.height * dpr));
    headVisible = getComputedStyle(hero.querySelector(".hs-head")).display !== "none";
  }
  function spawnDust() {
    var x = 0.06 + Math.random() * 0.24, y = 0.08 + Math.random() * 0.85;
    parts.push({ x: x * W, y: y * H, vx: -(0.15 + Math.random() * 0.5) * dpr, vy: (Math.random() - .6) * 0.25 * dpr,
      s: (1.5 + Math.random() * 3.5) * dpr, a: 0, life: 0, max: 160 + Math.random() * 200, rot: Math.random() * 6, vr: (Math.random() - .5) * .04 });
  }
  function spawnSpark() {
    sparks.push({ t: 0, sp: 0.006 + Math.random() * 0.008, off: (Math.random() - .5) * 0.05, wob: Math.random() * 6, gold: Math.random() < .35, s: (0.8 + Math.random() * 1.6) * dpr });
  }
  function frame(now) {
    if (!running) return;
    var dt = Math.min(3, (now - (last || now)) / 16.7); last = now;
    ctx.clearRect(0, 0, W, H);
    if (headVisible && parts.length < 70 && Math.random() < 0.5 * dt) spawnDust();
    if (sparks.length < 40 && Math.random() < 0.45 * dt) spawnSpark();
    for (var i = parts.length - 1; i >= 0; i--) {
      var p = parts[i]; p.life += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.rot += p.vr * dt;
      var k = p.life / p.max; if (k >= 1) { parts.splice(i, 1); continue; }
      ctx.globalAlpha = Math.sin(Math.PI * k) * 0.32; ctx.fillStyle = "#4fc9c2";
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot); ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * 0.7); ctx.restore();
    }
    var tx = TIP[0] * W, ty = TIP[1] * H, px = PRINT[0] * W, py = PRINT[1] * H;
    for (var j = sparks.length - 1; j >= 0; j--) {
      var q = sparks[j]; q.t += q.sp * dt; if (q.t >= 1) { sparks.splice(j, 1); continue; }
      var e = q.t, x = tx + (px - tx) * e, y = ty + (py - ty) * e + Math.sin(e * 9 + q.wob) * H * 0.012 + q.off * H * (1 - e) * e * 4;
      ctx.globalAlpha = Math.sin(Math.PI * e) * 0.9; ctx.fillStyle = q.gold ? "#e0a85a" : "#7fe0d8";
      ctx.beginPath(); ctx.arc(x, y, q.s, 0, 7); ctx.fill();
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(frame);
  }
  size(); var rt; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(size, 120); });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { es.forEach(function (en) {
    if (en.isIntersecting && !running) { running = true; last = 0; requestAnimationFrame(frame); } else if (!en.isIntersecting) running = false; }); }).observe(hero);
  else { running = true; requestAnimationFrame(frame); }
})();
</script>
</body>'''
rep('</body>', js)
open(f, 'w').write(s); print('ok')
