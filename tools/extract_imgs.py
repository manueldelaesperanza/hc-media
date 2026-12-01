"""Saca las imágenes de los resultados guardados del navegador.
Formatos: 'IMGNNN:data:image/jpeg;base64,...' (entera) o 'PARTNNN.i/n:<trozo>:END' (por trozos).
Uso: python3 tools/extract_imgs.py <dir_tool_results> <dir_salida>"""
import base64, glob, json, os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
parts = {}
whole = {}
for f in sorted(glob.glob(os.path.join(src, '*'))):
    if not (f.endswith('.txt') or f.endswith('.json')):
        continue
    t = open(f, errors='ignore').read()
    if 'IMG' not in t and 'PART' not in t:
        continue
    try:
        t = ''.join(x.get('text', '') for x in json.loads(t))
    except Exception:
        pass
    for k, b64 in re.findall(r'IMG(\d{3}):data:image/jpeg;base64,([A-Za-z0-9+/=]+)', t):
        try:
            data = base64.b64decode(b64)
            if len(data) > len(whole.get(k, b'')):
                whole[k] = data
        except Exception:
            pass
    for k, i, n, chunk in re.findall(r'PART(\d{3})\.(\d+)/(\d+):([A-Za-z0-9+/=:;,a-z]*?):END', t):
        parts.setdefault(k, {})[int(i)] = chunk
        parts[k]['n'] = int(n)
for k, p in parts.items():
    n = p.pop('n')
    if all(i in p for i in range(n)):
        s = ''.join(p[i] for i in range(n))
        b64 = s.split('base64,', 1)[1]
        whole[k] = base64.b64decode(b64)
    else:
        print(k, 'faltan trozos', sorted(p))
for k, data in sorted(whole.items()):
    open(os.path.join(out, f'{k}.jpg'), 'wb').write(data)
print(' '.join(sorted(whole)))
