import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:80], c)
    s = s.replace(a, b)

ARR = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
DL = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 2.5v8M4.5 7.5L8 11l3.5-3.5M3 13.5h10"/></svg>'
CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>'
PDF = 'HCA-White-Paper.pdf'
PAGES = 15

# ---------- Navigation ----------
rep('<a href="#faq">FAQ</a><a href="#contact">Contact</a></nav>',
    '<a href="#faq">FAQ</a><a href="#white-paper">White paper</a><a href="#contact">Contact</a></nav>')
rep('<a href="#faq">FAQ</a><a href="#contact">Contact</a>\n',
    '<a href="#faq">FAQ</a><a href="#white-paper">White paper</a><a href="#contact">Contact</a>\n')
rep('<li><a href="#faq">FAQ</a></li><li><a href="#contact">Contact</a></li>',
    '<li><a href="#faq">FAQ</a></li><li><a href="#white-paper">White paper</a></li><li><a href="#contact">Contact</a></li>')

# ---------- Privacy policy: name the new form ----------
rep('Messages sent through our contact form are delivered to our inbox by FormSubmit (formsubmit.co).',
    'Messages sent through our contact form and white paper download form are delivered to our inbox by FormSubmit (formsubmit.co).')

# ---------- Home teaser (after the classifier research section) ----------
teaser = f'''
<section class="section tint wp-teaser">
  <div class="wrap split">
    <a class="wp-cover" href="#white-paper" aria-label="Open the white paper page">
      <span class="sheet s3" aria-hidden="true"></span><span class="sheet s2" aria-hidden="true"></span>
      <img src="white-paper/page-01.webp" width="1240" height="1673" alt="Cover of the white paper Human Control Assertion" loading="lazy" draggable="false">
    </a>
    <div>
      <span class="prompt">white paper</span>
      <h2>Human Control Assertion.</h2>
      <p class="body">Assessing who controlled an action in an agentic workflow. Our foundational white paper, written by the three founders.</p>
      <div class="wp-meta"><span>December 2026</span><span>{PAGES} pages</span><span>PDF</span></div>
      <div class="cta-row">
        <a class="btn btn-primary" href="#wp-get">Download the white paper {DL}</a>
        <a class="btn btn-ghost" href="#wp-read">Read online</a>
      </div>
    </div>
  </div>
</section>
'''
i = s.index('<section class="section" id="research">')
j = s.index('</section>', i) + len('</section>')
s = s[:j] + '\n' + teaser + s[j:]

# ---------- White paper page ----------
toc = [
    'What does an approval log leave open?',
    'Where human control evidence matters',
    'When could evidence of human control reduce risk?',
    'Where HCA fits in an agent workflow',
    'How does an approval stay tied to the action that runs?',
    'How should a pilot establish whether HCA works?',
]
toc_html = ''.join(f'<li><span class="n">{k+1:02d}</span><span>{t}</span></li>' for k, t in enumerate(toc))
pages_html = ''.join(
    f'<img class="wp-page" src="white-paper/page-{n:02d}.webp" srcset="white-paper/page-{n:02d}.webp 1240w, white-paper/page-{n:02d}-hd.webp 1800w" sizes="(max-width: 640px) 200vw, 820px" width="1240" height="1673" alt="White paper, page {n} of {PAGES}" loading="{"eager" if n == 1 else "lazy"}" decoding="async" draggable="false" data-n="{n}">'
    for n in range(1, PAGES + 1))

page = f'''<div data-page="white-paper" data-title="Human Control White Paper" hidden>
<section class="hero page-hero wp-hero">
  <div class="wrap">
    <div class="hero-copy">
      <span class="prompt">white paper</span>
      <h1>Human Control Assertion.</h1>
      <p class="lead">Assessing who controlled an action in an agentic workflow. Our foundational white paper, written by the three founders.</p>
      <div class="wp-meta"><span>December 2026</span><span>{PAGES} pages</span><span>PDF</span></div>
      <div class="cta-row">
        <a class="btn btn-primary" href="#wp-get">Download the white paper {DL}</a>
        <a class="btn btn-ghost" href="#wp-read">Read online</a>
      </div>
    </div>
    <a class="wp-cover" href="#wp-read" aria-label="Read the white paper online">
      <span class="sheet s3" aria-hidden="true"></span><span class="sheet s2" aria-hidden="true"></span>
      <img src="white-paper/page-01.webp" width="1240" height="1673" alt="Cover of the white paper Human Control Assertion" draggable="false">
    </a>
  </div>
</section>

<section class="section" id="wp-get">
  <div class="wrap wp-get">
    <div class="wp-inside">
      <span class="prompt">inside</span>
      <h2>Six questions, answered.</h2>
      <ol class="wp-toc">{toc_html}</ol>
      <div class="wp-authors">
        <span class="tag">Authors</span>
        <p><b>Houda Berached</b> · CEO</p><p><b>Wassim Kezai</b> · CPO</p><p><b>Ahmed Benmessaoud</b> · CTO</p>
      </div>
    </div>

    <div class="wp-card">
      <form class="wp-form" data-wp-form novalidate>
        <div class="wp-card-head">
          <span class="wp-ico" aria-hidden="true">{DL}</span>
          <div><h3>Get the PDF</h3><p class="body">Three fields. The download starts right away.</p></div>
        </div>
        <div class="f"><label for="wp-name">Full name</label><input id="wp-name" name="name" type="text" autocomplete="name" required></div>
        <div class="f"><label for="wp-email">Work email</label><input id="wp-email" name="email" type="email" autocomplete="email" required></div>
        <div class="f"><label for="wp-company">Company</label><input id="wp-company" name="company" type="text" autocomplete="organization" required></div>
        <label class="consent"><input type="checkbox" name="consent" value="yes" required><span>I agree that Human Control may contact me about this white paper, as described in the <a href="#privacy">Privacy Policy</a>.</span></label>
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn btn-primary wp-submit" type="submit">Download the white paper {DL}</button>
        <p class="form-msg" role="status" aria-live="polite"></p>
      </form>
      <div class="wp-done" hidden>
        <span class="wp-ico ok" aria-hidden="true">{CHECK}</span>
        <h3>Your download has started.</h3>
        <p class="body">If it didn't, use the button below. Questions or feedback: info@human-control.com.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{PDF}" download="Human-Control-Assertion-White-Paper.pdf" data-wp-file>Download the PDF {DL}</a>
          <a class="btn btn-ghost" href="#contact-organization">Talk to the founders</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section tint" id="wp-read">
  <div class="wrap">
    <div class="section-head">
      <span class="prompt">read online</span>
      <div><h2>Read it here.</h2><p class="body">The full white paper, page by page, without leaving the site.</p></div>
    </div>
    <div class="reader" data-reader>
      <div class="reader-bar">
        <span class="reader-title">Human Control Assertion · White paper</span>
        <div class="reader-ctl">
          <button type="button" data-prev aria-label="Previous page"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M10 3.5L5.5 8l4.5 4.5"/></svg></button>
          <span class="reader-n" aria-live="polite">Page <b data-cur>1</b> / {PAGES}</span>
          <button type="button" data-next aria-label="Next page"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6 3.5L10.5 8 6 12.5"/></svg></button>
          <button type="button" data-full aria-label="Full screen" hidden><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2.5 6V2.5H6M10 2.5h3.5V6M13.5 10v3.5H10M6 13.5H2.5V10"/></svg></button>
        </div>
      </div>
      <p class="reader-note">Pinch to zoom on a page.</p>
      <div class="reader-pages" tabindex="0" aria-label="White paper pages" oncontextmenu="return false" ondragstart="return false" oncopy="return false" oncut="return false">{pages_html}</div>
    </div>
  </div>
</section>

<section class="band">
  <canvas data-fingerprint data-rings="20" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="band-copy">
      <span class="prompt">partner program</span>
      <h2>Evaluate HCA on one action, free.</h2>
      <div class="cta-row"><a class="btn btn-primary btn-partner" href="#contact-organization">Become a partner {ARR}</a><a class="btn btn-ghost" href="#contact-investor">I'm an investor</a></div>
    </div>
  </div>
</section>
</div>
'''
rep('<div data-page="contact"', page + '<div data-page="contact"')

# ---------- CSS ----------
css = '''
@media (max-width: 1360px) {
  .nav, .header-cta .btn-ghost { display: none; }
  .menu-btn { display: grid; place-items: center; }
  .site-header.open .mobile-nav { display: block; }
}
@media (min-width: 1361px) { .nav { gap: 16px; } .header-cta { gap: 8px; } .header-cta .btn { padding-inline: 13px; } }
/* ---------- White paper ---------- */
.wp-meta { display: flex; flex-wrap: wrap; gap: 8px; }
.wp-meta span { font-size: .8125rem; font-weight: 500; color: var(--fg-2); border: 1px solid var(--line-2); border-radius: 99px; padding: 5px 12px; background: color-mix(in srgb, var(--bg) 60%, transparent); }
.wp-cover { position: relative; display: block; width: 100%; max-width: 360px; justify-self: center; aspect-ratio: 1240 / 1673; text-decoration: none; }
.wp-cover img, .wp-cover .sheet { position: absolute; inset: 0; width: 100%; height: 100%; border-radius: 8px; }
.wp-cover img { object-fit: cover; box-shadow: 0 1px 2px rgba(10,20,40,.08), 0 30px 60px -22px rgba(10,20,40,.45); transition: transform .35s ease; background: #fff; }
.wp-cover .sheet { background: #fff; border: 1px solid var(--line); }
.wp-cover .s2 { transform: rotate(3deg) translate(10px, 6px); opacity: .85; }
.wp-cover .s3 { transform: rotate(6deg) translate(20px, 12px); opacity: .55; }
.wp-cover:hover img { transform: translateY(-6px) rotate(-1deg); }
.wp-hero .wrap { align-items: center; }
.wp-hero .wp-cover { max-width: 300px; justify-self: end; }
.wp-hero .wp-cover .sheet { background: #dfe6f1; border-color: transparent; }
.wp-hero .wp-meta span { color: var(--fg-2); border-color: var(--line-2); background: rgba(255,255,255,.04); }
@media (max-width: 860px) { .wp-hero .wp-cover { justify-self: start; max-width: 220px; margin-top: 8px; } .page-hero.wp-hero .wrap { grid-template-columns: minmax(0, 1fr); } }
.wp-teaser .split { grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr); }
@media (max-width: 860px) { .wp-teaser .split { grid-template-columns: minmax(0, 1fr); } .wp-teaser .wp-cover { max-width: 240px; justify-self: start; } }

.wp-get { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 460px); gap: 64px; align-items: start; }
.wp-inside { display: grid; gap: 22px; }
.wp-toc { list-style: none; margin: 8px 0 0; padding: 0; display: grid; border-top: 1px solid var(--line); }
.wp-toc li { display: grid; grid-template-columns: 44px minmax(0, 1fr); gap: 12px; align-items: baseline; padding: 15px 0; border-bottom: 1px solid var(--line); font-weight: 500; color: var(--fg); }
.wp-toc .n { font-size: .8125rem; font-weight: 700; color: var(--teal); font-variant-numeric: tabular-nums; }
.wp-authors { display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: baseline; color: var(--fg-2); font-size: .9375rem; }
.wp-authors .tag { width: 100%; font-size: .75rem; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: var(--teal); }
.wp-authors b { color: var(--fg); font-weight: 600; }
.wp-card { position: sticky; top: 100px; background: var(--bg); border: 1px solid var(--line); border-radius: 20px; padding: 30px; box-shadow: var(--shadow-lg); overflow: hidden; }
.wp-card::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 3px; background: linear-gradient(90deg, var(--navy), var(--teal), var(--gold)); }
.wp-form, .wp-done { display: grid; gap: 20px; }
.wp-card-head { display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 14px; align-items: center; }
.wp-card-head h3 { font-size: 1.375rem; }
.wp-card-head .body { font-size: .9375rem; margin-top: 2px; }
.wp-ico { width: 48px; height: 48px; border-radius: 14px; display: grid; place-items: center; color: #fff; background: linear-gradient(145deg, var(--navy), var(--teal)); box-shadow: 0 10px 20px -10px rgba(6,96,104,.6); }
.wp-ico svg { width: 22px; height: 22px; }
.wp-ico.ok { background: linear-gradient(145deg, var(--teal), var(--teal-2)); }
.wp-submit { justify-content: center; width: 100%; padding-block: 15px; }
.wp-submit[disabled] { opacity: .7; cursor: progress; }
.wp-form .consent { font-size: .8125rem; }
@media (max-width: 960px) { .wp-get { grid-template-columns: minmax(0, 1fr); gap: 44px; } .wp-card { position: static; } }
@media (max-width: 520px) { .wp-card { padding: 22px; } }

.reader { border: 1px solid var(--line); border-radius: 20px; background: #e9edf4; box-shadow: var(--shadow-lg); overflow: hidden; }
.reader-bar { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; padding: 12px 16px 12px 20px; background: linear-gradient(90deg, #0a1428, #14264a); color: #fff; }
.reader-title { font-weight: 600; font-size: .9375rem; }
.reader-ctl { display: flex; align-items: center; gap: 8px; }
.reader-ctl button { width: 36px; height: 36px; border-radius: 10px; border: 1px solid rgba(169,188,226,.3); background: rgba(255,255,255,.05); color: #fff; display: grid; place-items: center; cursor: pointer; }
.reader-ctl button:hover { border-color: var(--teal-l); background: rgba(255,255,255,.1); }
.reader-ctl button svg { width: 16px; height: 16px; }
.reader-n { font-size: .875rem; color: #b4c1d8; min-width: 92px; text-align: center; font-variant-numeric: tabular-nums; }
.reader-n b { color: #fff; font-weight: 600; }
.reader-ctl .btn { margin-left: 6px; }
.reader-pages { height: min(82vh, 1100px); overflow-y: auto; padding: 28px; display: grid; gap: 24px; justify-items: center; scroll-behavior: smooth; overscroll-behavior: contain; }
.reader-pages:focus-visible { outline-offset: -3px; }
.reader-note { display: none; margin: 0; padding: 8px 12px 0; text-align: center; font-size: .8125rem; color: var(--fg-3); }
.reader-pages, .wp-cover { -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; }
.wp-page, .wp-cover img { pointer-events: none; -webkit-user-drag: none; }
@media print { [data-page="white-paper"] .reader, .wp-cover { display: none !important; } }
.wp-page { width: 100%; max-width: 820px; height: auto; background: #fff; border-radius: 4px; box-shadow: 0 1px 3px rgba(10,20,40,.1), 0 18px 40px -22px rgba(10,20,40,.35); }
.reader:fullscreen { border-radius: 0; display: flex; flex-direction: column; }
.reader:fullscreen .reader-pages { height: auto; flex: 1; }
@media (max-width: 640px), (pointer: coarse) and (max-width: 1100px) {
  /* phone & tablet: pages flow with the page scroll (no scroll trap), controls stay visible, pinch to zoom */
  .reader { overflow: clip; border-radius: 16px; }
  .reader-title { display: none; }
  @media (min-width: 641px) { .reader-title { display: inline; } .reader-bar { justify-content: space-between; } .reader-pages { padding: 20px; gap: 18px; } }
  .reader-bar { justify-content: center; padding: 10px; position: sticky; top: 74px; z-index: 5; border-radius: 16px 16px 0 0; }
  .reader-pages { height: auto; overflow: visible; padding: 10px; gap: 10px; }
  .reader:fullscreen .reader-pages { overflow-y: auto; }
  .wp-page { border-radius: 2px; }
  .reader-note { display: block; }
}
'''
rep('</style>', css + '</style>')

# ---------- JS ----------
js = '''
  /* ---------- White paper: short form -> notification to info@, then the PDF downloads ---------- */
  $$("[data-wp-form]").forEach(function (form) {
    var card = form.closest(".wp-card"), done = $(".wp-done", card), msg = $(".form-msg", form), btn = $(".wp-submit", form);
    var file = $("[data-wp-file]", card);
    function showDone(auto) {
      form.hidden = true; done.hidden = false;
      if (auto) { try { file.click(); } catch (e) {} }
    }
    try { if (localStorage.getItem("hc-wp-v1") === "1") { form.hidden = true; done.hidden = false; $("h3", done).textContent = "Welcome back. Your copy is ready."; } } catch (e) {}
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = null;
      $$("[required]", form).forEach(function (i) {
        var ok = i.type === "checkbox" ? i.checked : i.value.trim() && (i.type !== "email" || /^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(i.value));
        var wrap = i.closest(".f"); if (wrap) wrap.classList.toggle("invalid", !ok);
        if (!ok && !bad) bad = i;
      });
      if (bad) { msg.textContent = bad.type === "checkbox" ? "Please accept the privacy notice to continue." : "Please fill in the highlighted fields."; bad.focus(); return; }
      if ($('[name="_honey"]', form).value) return;
      msg.textContent = ""; btn.disabled = true;
      function v(k) { return $('[name="' + k + '"]', form).value.trim(); }
      var data = {
        name: v("name"), email: v("email"), company: v("company"),
        request: "White paper download", page: location.href.split("#")[0],
        _subject: "[Human Control] White paper download: " + v("company"),
        _template: "table", _replyto: v("email")
      };
      var send = /^https?:$/.test(location.protocol) && window.fetch
        ? fetch("https://formsubmit.co/ajax/" + HC_CONFIG.email, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) }).catch(function () {})
        : Promise.resolve();
      var finished = false;
      function finish() { if (finished) return; finished = true; btn.disabled = false; try { localStorage.setItem("hc-wp-v1", "1"); } catch (e) {} showDone(true); }
      send.then(finish); setTimeout(finish, 5000);
    });
  });

  /* ---------- White paper reader: page counter, prev/next, full screen ---------- */
  $$("[data-reader]").forEach(function (rd) {
    var box = $(".reader-pages", rd), pages = $$(".wp-page", rd), cur = $("[data-cur]", rd), n = 1;
    function inner() { return box.scrollHeight > box.clientHeight + 4 && getComputedStyle(box).overflowY !== "visible"; }
    function go(k) {
      k = Math.max(1, Math.min(pages.length, k)); var beh = reduce ? "auto" : "smooth";
      if (inner()) { box.scrollTo({ top: pages[k - 1].offsetTop - box.offsetTop - 12, behavior: beh }); return; }
      var bar = $(".reader-bar", rd), off = 74 + (bar ? bar.offsetHeight : 0) + 8;
      window.scrollTo({ top: pages[k - 1].getBoundingClientRect().top + window.scrollY - off, behavior: beh });
    }
    function update() {
      var ref = inner() ? box.getBoundingClientRect().top + box.clientHeight * 0.35 : window.innerHeight * 0.4, best = 1;
      pages.forEach(function (p, i) { if (p.getBoundingClientRect().top <= ref) best = i + 1; });
      if (best !== n) { n = best; cur.textContent = n; }
    }
    box.addEventListener("scroll", function () { window.requestAnimationFrame(update); }, { passive: true });
    window.addEventListener("scroll", function () { if (!inner()) window.requestAnimationFrame(update); }, { passive: true });
    $("[data-prev]", rd).addEventListener("click", function () { go(n - 1); });
    $("[data-next]", rd).addEventListener("click", function () { go(n + 1); });
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "PageDown") { e.preventDefault(); go(n + 1); }
      if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); go(n - 1); }
    });
    ["contextmenu", "copy", "cut", "dragstart", "selectstart"].forEach(function (t) { rd.addEventListener(t, function (e) { e.preventDefault(); }); });
    rd.addEventListener("keydown", function (e) { var k = (e.key || "").toLowerCase(); if ((e.ctrlKey || e.metaKey) && (k === "s" || k === "c" || k === "p" || k === "a")) e.preventDefault(); });
    var fs = $("[data-full]", rd);
    if (rd.requestFullscreen) {
      fs.hidden = false;
      fs.addEventListener("click", function () { if (document.fullscreenElement) document.exitFullscreen(); else rd.requestFullscreen().catch(function () {}); });
    }
  });
'''
anchor = '  /* ---------- Contact form: customer / investor / partner, delivered to info@human-control.com ---------- */'
rep(anchor, js + '\n' + anchor)

open(dst, 'w').write(s)
print('ok', len(s))
