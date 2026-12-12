"""Build index.html for GitHub Pages from the claude.ai artifact's HTML.
Usage: python3 tools/build.py path/to/artifact.html
Adds the Home Screen icon, manifest and iOS meta tags to <head>."""
import sys,pathlib
s=pathlib.Path(sys.argv[1]).read_text()
a='</head><body>';assert s.count(a)==1,'expected one </head><body>'
s=s.replace(a,'<link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="icon-192.png"><link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Sculpt"><meta name="theme-color" content="#0b0b0d">\n'+a,1)
b="var l=document.createElement('link');l.rel='apple-touch-icon';l.href=c.toDataURL('image/png');h.appendChild(l)"
if b in s and "if(!document.querySelector('link[rel=apple-touch-icon]'))" not in s:
    s=s.replace(b,"if(!document.querySelector('link[rel=apple-touch-icon]')){"+b+"}")
pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').write_text(s)
print('index.html built')
