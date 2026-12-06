import sys
f = sys.argv[1]; s = open(f).read()
i = s.index('<footer class="site-footer">'); j = s.index('</footer>') + 9
LOGO = '<svg class="c logo-c" viewBox="2.5 2.5 86 95" aria-hidden="true" stroke-width="9"><path d="M82.94 22.36A43 43 0 1 0 82.94 77.64"/><path d="M68.64 27.79A29 29 0 1 0 68.64 72.21"/><path d="M58.17 37.42A15 15 0 1 0 58.17 62.58"/><circle cx="50" cy="50" r="4.6"/></svg>'
OUT = '<svg class="ext" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 11l6-6M6 5h5v5"/></svg>'
ARR = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
LI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.6 4.77 6V21h-4v-5.1c0-1.22-.02-2.8-1.7-2.8-1.71 0-1.97 1.33-1.97 2.7V21h-4z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/></svg>'
UP = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 13V3M4 7l4-4 4 4"/></svg>'
ext = lambda href, t: f'<a href="{href}" target="_blank" rel="noopener">{t} {OUT}</a>'

footer = f'''<footer class="site-footer ft">
  <div class="ft-glow" aria-hidden="true"></div>
  <div class="wrap">
    <div class="ft-top">
      <div class="ft-brand">
        <a class="wordmark" href="#home" aria-label="Human Control, home"><span aria-hidden="true">Human</span><span class="gap"></span>{LOGO}<span aria-hidden="true">ontrol</span></a>
        <span class="prompt">Stay ahead of AI</span>
        <p>Human Control Assertion (HCA) is signed, action-bound evidence of whether a person or an automated agent controlled the interaction behind a consequential action.</p>
        <div class="ft-social">
          <a class="ft-ico" href="https://www.linkedin.com/company/humancontrol/" target="_blank" rel="noopener" aria-label="Human Control on LinkedIn">{LI}</a>
          <a class="ft-ico" href="mailto:info@human-control.com" aria-label="Email info@human-control.com">{MAIL}</a>
          <a class="ft-mail" href="mailto:info@human-control.com">info@human-control.com</a>
        </div>
      </div>
      <a class="ft-wp" href="#white-paper">
        <span class="ft-wp-cover"><img src="white-paper/page-01.webp" width="1240" height="1673" alt="" loading="lazy" draggable="false"></span>
        <span class="ft-wp-txt">
          <span class="ft-wp-k">White paper · December 2026</span>
          <b>Human Control Assertion</b>
          <span class="ft-wp-s">Assessing who controlled an action in an agentic workflow.</span>
          <span class="ft-wp-go">Read the white paper {ARR}</span>
        </span>
      </a>
    </div>

    <nav class="ft-cols" aria-label="Footer">
      <div><h4>Product</h4><ul><li><a href="#how-it-works">Technology</a></li><li><a href="#use-cases">Solutions</a></li><li><a href="#security">Security</a></li><li><a href="#pricing">Pricing</a></li></ul></div>
      <div><h4>Resources</h4><ul><li><a href="#white-paper">White paper</a></li><li><a href="#faq">FAQ</a></li><li>{ext("https://demo.human-control.com/", "Live demo")}</li><li><a href="https://platform.human-control.com/" target="_blank" rel="noopener"><svg class="ico-user" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="8" cy="5.2" r="2.7"/><path d="M2.8 14c.5-2.9 2.6-4.6 5.2-4.6s4.7 1.7 5.2 4.6"/></svg>Console {OUT}</a></li></ul></div>
      <div><h4>Founders</h4><ul><li><a href="https://www.linkedin.com/in/houda-berached-b22961216/" target="_blank" rel="noopener">Houda Berached <span class="muted">· CEO</span></a></li><li><a href="https://www.linkedin.com/in/wassim-kezai/" target="_blank" rel="noopener">Wassim Kezai <span class="muted">· CPO</span></a></li><li><a href="https://www.linkedin.com/in/ahmed-benmessaoud-173663159/" target="_blank" rel="noopener">Ahmed Benmessaoud <span class="muted">· CTO</span></a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="#contact-organization">Organizations</a></li><li><a href="#contact-integrator">Integrators</a></li><li><a href="#contact-investor">Investors</a></li><li><a href="#contact">Contact</a></li></ul></div>
      <div><h4>Legal</h4><ul><li><a href="#terms">Terms of Use</a></li><li><a href="#privacy">Privacy Policy</a></li><li><a href="#data-privacy">Data Privacy</a></li><li><a href="#bipa">BIPA</a></li><li><a href="#gdpr">GDPR</a></li></ul></div>
    </nav>

    <div class="ft-base">
      <span>© 2026 Human Control, Inc. · Delaware corporation</span>
      <span class="ft-base-mid">Human Control Assertion · control-origin evidence</span>
      <a class="ft-top-link" href="#home" data-top>Back to top {UP}</a>
    </div>
  </div>
  <div class="ft-mark" aria-hidden="true">Human Control</div>
</footer>'''
s = s[:i] + footer + s[j:]

css = '''
/* ---------- Footer v2 ---------- */
.ft { position: relative; overflow: hidden; padding-block: 0; border-top: 0;
  background: radial-gradient(900px 420px at 12% 0%, rgba(37, 57, 94, .55), transparent 65%), radial-gradient(800px 400px at 95% 10%, rgba(6, 96, 104, .28), transparent 60%), linear-gradient(180deg, #0a1428 0%, #060d1b 100%); }
.ft::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 1px; background: linear-gradient(90deg, transparent, rgba(60,188,182,.6), rgba(213,154,76,.5), transparent); }
.ft .wrap { position: relative; z-index: 1; }
.ft-top { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 56px; align-items: center; padding-block: 72px 56px; border-bottom: 1px solid var(--line); }
.ft-brand { display: grid; gap: 18px; justify-items: start; max-width: 520px; }
.ft-brand .wordmark { font-size: 1.75rem; color: #fff; }
.ft-brand p { color: var(--fg-2); font-size: .9375rem; line-height: 1.65; }
.ft-social { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 4px; }
.ft-ico { width: 40px; height: 40px; border-radius: 12px; display: grid; place-items: center; color: #dbe3f1; border: 1px solid var(--line-2); background: rgba(255,255,255,.03); transition: border-color .2s, background .2s, color .2s, transform .2s; }
.ft-ico svg { width: 18px; height: 18px; }
.ft-ico:hover { color: #fff; border-color: var(--teal-l); background: rgba(60,188,182,.12); transform: translateY(-2px); }
.ft-mail { color: var(--fg-2); text-decoration: none; font-size: .9375rem; margin-left: 6px; border-bottom: 1px solid transparent; }
.ft-mail:hover { color: #fff; border-bottom-color: var(--teal-l); }

.ft-wp { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 24px; align-items: center; padding: 22px; border-radius: 20px; text-decoration: none; color: inherit;
  background: linear-gradient(145deg, rgba(255,255,255,.06), rgba(255,255,255,.02)); border: 1px solid rgba(169,188,226,.18); box-shadow: 0 30px 60px -30px rgba(0,0,0,.6); transition: border-color .25s, transform .25s, background .25s; }
.ft-wp:hover { border-color: rgba(60,188,182,.55); transform: translateY(-3px); background: linear-gradient(145deg, rgba(60,188,182,.10), rgba(255,255,255,.02)); }
.ft-wp-cover { display: block; aspect-ratio: 1240 / 1673; border-radius: 6px; overflow: hidden; background: #fff; box-shadow: 0 14px 30px -12px rgba(0,0,0,.7); transform: rotate(-3deg); transition: transform .3s; }
.ft-wp:hover .ft-wp-cover { transform: rotate(0deg) scale(1.03); }
.ft-wp-cover img { width: 100%; height: 100%; object-fit: cover; display: block; pointer-events: none; }
.ft-wp-txt { display: grid; gap: 6px; }
.ft-wp-k { font-size: .75rem; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: var(--teal-l); }
.ft-wp-txt b { font-size: 1.375rem; font-weight: 650; letter-spacing: -0.03em; color: #fff; line-height: 1.2; }
.ft-wp-s { color: var(--fg-2); font-size: .9375rem; }
.ft-wp-go { display: inline-flex; align-items: center; gap: 8px; margin-top: 8px; font-weight: 600; font-size: .9375rem; color: #fff; }
.ft-wp-go svg { width: 16px; height: 16px; transition: transform .2s; }
.ft-wp:hover .ft-wp-go svg { transform: translateX(4px); }

.ft-cols { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 32px; padding-block: 48px; }
.ft-cols h4 { margin: 0 0 16px; font-size: .75rem; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--teal-l); }
.ft-cols ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 11px; }
.ft-cols a { color: var(--fg-2); text-decoration: none; font-size: .9375rem; display: inline; transition: color .15s; }
.ft-cols a:hover { color: #fff; }
.ft-cols .ext { width: 12px; height: 12px; opacity: .7; vertical-align: -1px; margin-left: 4px; }
.ft-cols .muted { color: var(--fg-3); }

.ft-base { display: flex; justify-content: space-between; align-items: center; gap: 12px 24px; flex-wrap: wrap; padding-block: 22px 28px; border-top: 1px solid var(--line); font-size: .8125rem; color: var(--fg-3); }
.ft-top-link { display: inline-flex; align-items: center; gap: 8px; color: var(--fg-2); text-decoration: none; font-weight: 500; padding: 8px 12px; border: 1px solid var(--line-2); border-radius: 10px; transition: color .2s, border-color .2s; }
.ft-top-link svg { width: 14px; height: 14px; }
.ft-top-link:hover { color: #fff; border-color: var(--teal-l); }
.ft-mark { position: relative; z-index: 0; font-weight: 700; letter-spacing: -0.06em; line-height: .78; white-space: nowrap; text-align: center;
  font-size: clamp(3rem, 13.4vw, 12.6rem); margin-top: 8px; margin-bottom: -0.12em; user-select: none; pointer-events: none;
  background: linear-gradient(180deg, rgba(169,188,226,.16) 0%, rgba(60,188,182,.07) 55%, rgba(10,20,40,0) 92%); -webkit-background-clip: text; background-clip: text; color: transparent; }

@media (max-width: 960px) {
  .ft-top { grid-template-columns: minmax(0, 1fr); gap: 36px; padding-block: 56px 44px; }
  .ft-cols { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px 24px; }
}
@media (max-width: 600px) {
  .ft-cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .ft-wp { grid-template-columns: 84px minmax(0, 1fr); gap: 18px; padding: 18px; }
  .ft-wp-txt b { font-size: 1.125rem; }
  .ft-base { flex-direction: column; align-items: flex-start; }
  .ft-base-mid { display: none; }
}
@media (prefers-reduced-motion: reduce) { .ft-wp, .ft-wp-cover, .ft-ico { transition: none; } }
'''
assert s.count('</style>') == 1
s = s.replace('</style>', css + '</style>')
# back to top: scroll without changing page
js = '''<script>
document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("[data-top]"); if (!a) return; e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); });
</script>
</body>'''
assert s.count('</body>') == 1
s = s.replace('</body>', js)
open(f, 'w').write(s); print('ok')
