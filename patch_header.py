import sys
f = sys.argv[1]; s = open(f).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)

# tag the header Console link so it can be styled as a plain link
rep('<a class="btn btn-ghost btn-sm" href="https://platform.human-control.com/" target="_blank" rel="noopener"><svg class="ico-user"',
    '<a class="btn btn-ghost btn-sm btn-console" href="https://platform.human-control.com/" target="_blank" rel="noopener"><svg class="ico-user"')

css = '''
/* ---------- Header v2: no needless outlines, centred navigation ---------- */
/* announcement: plain label with a live dot instead of an outlined pill */
.announce .tagk { border: 0; background: none; padding: 0; border-radius: 0; color: var(--gold-l); font-weight: 700; letter-spacing: .1em; display: inline-flex; align-items: center; gap: 8px; }
.announce .tagk::before { content: none; }
.announce .tagk { white-space: nowrap; }
@media (max-width: 760px) { .announce .tagk { display: none; } }
@keyframes tagPulse { 50% { box-shadow: 0 0 0 6px rgba(213, 154, 76, 0); } }
@media (prefers-reduced-motion: reduce) { .announce .tagk::before { animation: none; } }

.site-header .wrap { height: 72px; }
.wordmark { flex: none; }
.site-header .wordmark { font-size: 1.25rem; }

/* menu button: icon only, no box */
.menu-btn { border: 0; background: transparent; width: 44px; height: 44px; border-radius: 12px; }
.menu-btn:hover { background: var(--bg-2); }
.site-header.open .menu-btn { background: var(--bg-2); border: 0; }

/* Console: same shape as the other buttons, light fill, simple person icon */
.header-cta .btn-console, .mn-cta a[href^="https://platform"] {
  background: var(--bg-2); border: 1px solid var(--line-2); box-shadow: none; color: var(--navy); font-weight: 600; gap: 8px;
}
.header-cta .btn-console .ico-user, .mn-cta a[href^="https://platform"] .ico-user { width: 16px; height: 16px; color: var(--navy); }
.header-cta .btn-console:hover, .mn-cta a[href^="https://platform"]:hover { background: #fff; border-color: var(--teal); color: var(--navy); transform: translateY(-1px); }
.header-cta .btn-console svg:last-child, .mn-cta a[href^="https://platform"] svg:last-child { display: none; }

@media (min-width: 1361px) {
  .site-header .wrap { display: grid; grid-template-columns: minmax(max-content, 1fr) auto minmax(max-content, 1fr); gap: 20px; }
  .site-header .nav { justify-self: center; gap: 22px; }
  .site-header .nav a { font-size: .9375rem; padding-block: 24px 22px; }
  .header-cta { justify-self: end; gap: 10px; }
  .header-cta .btn { padding-inline: 14px; }
}
@media (max-width: 1360px) {
  .header-cta .btn-console { display: none; }
}
'''
rep('</style>', css + '</style>')

# Navigation order: what it is, what it solves, trust, research, then commercial and contact
NAV_OLD = '<a href="#how-it-works">Technology</a><a href="#use-cases">Solutions</a><a href="#security">Security</a><a href="#pricing">Pricing</a><a href="#faq">FAQ</a><a href="#white-paper">White paper</a><a href="#contact">Contact</a>'
NAV_NEW = '<a href="#how-it-works">Technology</a><a href="#use-cases">Solutions</a><a href="#security">Security</a><a href="#white-paper">White paper</a><a href="#pricing">Pricing</a><a href="#faq">FAQ</a><a href="#contact">Contact</a>'
rep(NAV_OLD, NAV_NEW, 2)
# Buttons: sign-in first, then demo, primary action last (far right)
import re
m = re.search(r'(<div class="header-cta">\s*)(<a class="btn[^"]*btn-demo"[^>]*>.*?</a>)(\s*)(<a class="btn[^"]*btn-console"[^>]*>.*?</a>)', s, re.S)
assert m
s = s[:m.start()] + m.group(1) + m.group(4) + m.group(3) + m.group(2) + s[m.end():]
open(f, 'w').write(s); print('ok')
