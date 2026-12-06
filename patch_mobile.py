import sys
f = sys.argv[1]; s = open(f).read()
css = '''
/* =====================================================================
   Phone polish — applies only at 600px and below; desktop is untouched
   ===================================================================== */
@media (max-width: 600px) {
  /* rhythm: less empty space between sections */
  .section { padding-block: 60px; }
  .section-head { margin-bottom: 30px; gap: 14px; }
  .page-hero .wrap { padding-block: 44px 48px; }
  .band .wrap { padding-block: 56px; }
  .lead { font-size: 1.0625rem; }

  /* home hero: one-line label, comfortable stack, full-width buttons */
  .hero-home .prompt { font-size: .6875rem; letter-spacing: .08em; }
  .hero-home .hero-copy { gap: 22px; }
  .hero .cta-row, .band .cta-row, .wp-teaser .cta-row { flex-direction: column; align-items: stretch; gap: 10px; }
  .hero .cta-row .btn, .band .cta-row .btn, .wp-teaser .cta-row .btn { justify-content: center; }

  /* key figures: compact 2 x 2 grid */
  .figs, .figs.figs-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
  .fig { padding: 18px 16px 16px; gap: 8px; border-radius: 14px; }
  .fig .n { font-size: 2.25rem; }
  .fig p { font-size: .875rem; line-height: 1.5; }
  .fig .src { font-size: .6875rem; }
  .fig .fp { display: none; }

  /* cards: tighter grid and padding */
  .grid-2, .grid-3, .grid-4 { gap: 12px; }
  .cell, .tint .cell { padding: 20px; border-radius: 14px; }
  .benefits { gap: 12px; }
  .benefit { padding: 18px; gap: 14px; border-radius: 14px; }
  .benefit .k { font-size: 1.375rem; }
  .plan { padding: 22px; border-radius: 16px; }
  .plans { gap: 12px; }

  /* white paper: smaller cover so the page starts with the essentials */
  .wp-hero .wp-cover { max-width: 150px; }
  .wp-teaser .wp-cover { max-width: 170px; }
  .wp-get { gap: 36px; }

  /* footer */
  .ft-top { padding-block: 48px 36px; gap: 28px; }
  .ft-brand .wordmark { font-size: 1.5rem; }
  .ft-cols { padding-block: 36px; gap: 28px 20px; }
}
@media (max-width: 360px) {
  .figs, .figs.figs-4 { grid-template-columns: minmax(0, 1fr); }
}
'''
assert s.count('</style>') == 1
s = s.replace('</style>', css + '</style>')
open(f, 'w').write(s); print('ok')
