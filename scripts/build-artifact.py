"""Lager en artifact-versjon av index.html (uten doctype/html/head/body)."""
import sys, re
src = open('index.html', encoding='utf-8').read()
body = src.split('<!--ARTIFACT-START-->')[1].split('<!--ARTIFACT-END-->')[0]
body = body.replace('</head>\n<body>\n', '')
open(sys.argv[1] if len(sys.argv) > 1 else 'artifact.html', 'w', encoding='utf-8').write(body)
