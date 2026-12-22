"""Genera la versione di scorta di CALIPER (PWA offline) in scorta/ a partire da index.html."""
import hashlib, pathlib, re, sys
# uso: python3 build_scorta.py [index.html di CALIPER] [cartella di uscita]
here = pathlib.Path(__file__).parent
src_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here / 'index.html'
src = src_path.read_text(encoding='utf-8')
s = src
s = re.sub(r'<link rel="artifact-thumbnail"[^>]*>\n?', '', s)
s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
s = s.replace('<claude-share class="csh"></claude-share>', '')
head = ('<link rel="manifest" href="manifest.webmanifest">\n'
        '<meta name="theme-color" content="#1f4d2b">\n'
        '<link rel="icon" href="icon-192.png">\n'
        '<link rel="apple-touch-icon" href="icon-180.png">\n'
        '<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-title" content="CALIPER">\n'
        '<script>window.CALIPER_SCORTA=true</script>\n')
assert s.count('</title>') == 1
s = s.replace('</title>', '</title>\n' + head, 1)
# quando arriva una versione nuova la pagina si ricarica da sola (una volta), cosi' non serve chiudere e riaprire;
# i dati sono gia' salvati sul telefono a ogni tocco
reg = ("<script>if('serviceWorker' in navigator){const had=!!navigator.serviceWorker.controller;let done=false;"
       "navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had&&!done){done=true;location.reload()}});"
       "addEventListener('load',()=>navigator.serviceWorker.register('sw.js').then(r=>r.update()).catch(()=>{}));"
       "document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')navigator.serviceWorker.getRegistration().then(r=>r&&r.update()).catch(()=>{})})}</script>\n</body>")
assert s.count('</body>') == 1
s = s.replace('</body>', reg, 1)
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else here / 'scorta'
out.mkdir(exist_ok=True)
(out / 'index.html').write_text(s, encoding='utf-8')
ver = hashlib.sha256(s.encode()).hexdigest()[:12]
sw = (here / 'sw_template.js').read_text(encoding='utf-8').replace('__VERSIONE__', ver)
(out / 'sw.js').write_text(sw, encoding='utf-8')
print('scorta pronta, versione', ver)
