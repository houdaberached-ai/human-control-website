set -e
python3 patch_wp.py human-control-website.html pkg/index.html >/dev/null
python3 patch_footer.py pkg/index.html >/dev/null
python3 patch_hero2.py pkg/index.html >/dev/null
python3 patch_mobile.py pkg/index.html >/dev/null
python3 patch_menu.py pkg/index.html >/dev/null
python3 patch_header.py pkg/index.html >/dev/null
python3 patch_dark.py pkg/index.html >/dev/null
python3 make_single.py pkg/index.html single/human-control-website.html
