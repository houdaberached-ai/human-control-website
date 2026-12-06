import base64, re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# drop HD srcset (1240 px pages are sharp enough on phones), inline every page image
s = re.sub(r' srcset="white-paper/page-\d\d\.webp 1240w, white-paper/page-\d\d-hd\.webp 1800w" sizes="[^"]*"', '', s)
cache = {}
def img(m):
    p = 'pkg/' + m.group(1)
    if p not in cache: cache[p] = 'data:image/webp;base64,' + b64(p)
    return 'src="' + cache[p] + '"'
s = re.sub(r'src="(white-paper/page-\d\d\.webp)"', img, s)
# PDF embedded once, turned into a download link at load time
pdf = b64('pkg/HCA-White-Paper.pdf')
n = s.count('href="HCA-White-Paper.pdf"'); assert n >= 1
s = s.replace('href="HCA-White-Paper.pdf"', 'href="#wp-get" data-pdf-link')
js = '<script type="application/octet-stream" id="hc-wp-pdf">' + pdf + '''</script>
<script>
(function () {
  var el = document.getElementById("hc-wp-pdf"); if (!el) return;
  try {
    var bin = atob(el.textContent.trim()), a = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i);
    var url = URL.createObjectURL(new Blob([a], { type: "application/pdf" }));
    document.querySelectorAll("[data-pdf-link]").forEach(function (l) { l.href = url; });
  } catch (e) {}
})();
</script>
</body>'''
assert s.count('</body>') == 1
s = s.replace('</body>', js)
assert 'white-paper/' not in s, re.findall(r'.{40}white-paper/.{40}', s)[:3]
open(dst, 'w').write(s); print('pages', len(cache), 'pdf links', n, 'size MB', round(len(s)/1e6, 2))
