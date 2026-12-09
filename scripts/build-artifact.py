"""Lager en artifact-versjon av index.html (uten doctype/html/head/body).
Bilder i assets/ bakes inn som data-URI, fordi artifact-sider ikke kan hente eksterne bilder."""
import sys, re, base64
src = open('index.html', encoding='utf-8').read()
body = src.split('<!--ARTIFACT-START-->')[1].split('<!--ARTIFACT-END-->')[0]
body = body.replace('</head>\n<body>\n', '')
TYPES = {'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'svg': 'image/svg+xml', 'png': 'image/png'}
cache = {}
def inline(m):
    attr, path = m.group(1), m.group(2)
    if path not in cache:
        mime = TYPES[path.rsplit('.', 1)[1].lower()]
        cache[path] = 'data:' + mime + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()
    return attr + '="' + cache[path] + '"'
body = re.sub(r'(src|href)="(assets/[^"]+\.(?:jpe?g|svg|png))"', inline, body)
open(sys.argv[1] if len(sys.argv) > 1 else 'artifact.html', 'w', encoding='utf-8').write(body)
