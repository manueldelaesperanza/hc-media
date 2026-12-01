"""Saca las imágenes 'IMGNNN:data:image/jpeg;base64,...' de los resultados guardados del navegador.
Uso: python3 tools/extract_imgs.py <dir_tool_results> <dir_salida>"""
import base64, glob, json, os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, '*javascript_tool*.txt'))):
    t = open(f).read()
    try:
        t = ''.join(x.get('text', '') for x in json.loads(t))
    except Exception:
        pass
    for k, b64 in re.findall(r'IMG(\d{3}):data:image/jpeg;base64,([A-Za-z0-9+/=]+)', t):
        p = os.path.join(out, f'{k}.jpg')
        open(p, 'wb').write(base64.b64decode(b64))
        print(k, os.path.getsize(p))
