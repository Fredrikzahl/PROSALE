"""Lager en artifact-versjon av index.html (uten doctype/html/head/body).
Bilder i assets/img bakes inn som data-URI, fordi artifact-sider ikke kan hente eksterne bilder."""
import sys, re, base64, os
src = open('index.html', encoding='utf-8').read()
body = src.split('<!--ARTIFACT-START-->')[1].split('<!--ARTIFACT-END-->')[0]
body = body.replace('</head>\n<body>\n', '')
cache = {}
def inline(m):
    path = m.group(1)
    if path not in cache:
        data = base64.b64encode(open(path, 'rb').read()).decode()
        cache[path] = 'data:image/jpeg;base64,' + data
    return 'src="' + cache[path] + '"'
body = re.sub(r'src="(assets/img/[^"]+\.jpe?g)"', inline, body)
open(sys.argv[1] if len(sys.argv) > 1 else 'artifact.html', 'w', encoding='utf-8').write(body)
