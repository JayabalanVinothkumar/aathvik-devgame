"""Puts pictures, voice clips and lines into index.html, and writes the pictures the game pages use to art/.
   python build.py  (needs pillow). Pictures come from out/ (run toys.py first), clips from voice/."""
import json, base64, io, os
from PIL import Image, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('ROOT', os.path.dirname(HERE)); OUT = os.path.join(HERE, 'out')
VOICE = os.environ.get('VOICE', os.path.join(HERE, 'voice'))
def load(n):
    im = Image.open(f'{OUT}/{n}.png').convert('RGBA')
    if n.startswith('board_'): im = ImageEnhance.Brightness(im.convert('RGB')).enhance(.86 if n != 'board_camp' else .95).convert('RGBA')
    return im
def webp(im, q=82, k=1):
    if k != 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    if im.getextrema()[3][0] == 255: im = im.convert('RGB')
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6, alpha_quality=88); return b.getvalue()
POSES = ['idle', 'blink', 'talk', 'wave1', 'wave2', 'walk1', 'walk2', 'cheer']
places = ['harbour', 'lantern', 'temple', 'lighthouse', 'castle', 'ship', 'whirl', 'mill', 'volcano', 'studio', 'penguinbay', 'crane', 'workshop', 'icevillage', 'garage', 'observatory', 'icepalace']
art = {n: webp(load(n), 84) for n in places + ['tree', 'swirl', 'blades', 'cloud1', 'cloud2', 'cloud3', 'sun', 'hill1', 'hill2', 'puff', 'fern', 'pine', 'drift', 'hill3', 'pad', 'tent', 'play', 'title', 'stone_done', 'stone_open', 'stone_shut'] + ['prize_' + p for p in places if p != 'studio']}
art |= {f'wave{i}': webp(load(f'wave{i}'), 80) for i in (1, 2, 3)} | {f'island{i}': webp(load(f'island{i}'), 80) for i in range(14)} | {f'board_{b}': webp(load(f'board_{b}'), 74) for b in ('bay', 'cave', 'vault', 'camp', 'ice', 'dock', 'village')} | {n: webp(load(n), 84, .6) for n in ('star_on', 'star_off')}
f = [load('juno_' + p) for p in POSES]; w, h = f[0].size; strip = Image.new('RGBA', (w * 8, h))
for i, im in enumerate(f): strip.paste(im, (i * w, 0))
art['juno'] = webp(strip, 84, .85)
os.makedirs(f'{ROOT}/art', exist_ok=True); os.makedirs(f'{ROOT}/icons', exist_ok=True)
for n, q, k in [('boat_top', 86, .8), ('juno_cheer', 86, 1), ('star_on', 86, 1), ('star_off', 86, 1), ('board_bay', 74, 1), ('board_cave', 74, 1), ('board_vault', 74, 1), ('board_ice', 74, 1), ('board_dock', 74, 1), ('board_village', 74, 1), ('fishy', 86, .8), ('goal', 86, .8), ('hut', 86, .9)] + [(f'penguin_{h}{d}', 86, .9) for h in 'ab' for d in 'nesw'] + [(n, 84, .9) for n in ('tile_ice', 'tile_red', 'tile_yellow', 'tile_blue', 'tile_block', 'crate_wood', 'crate_blue', 'crate_red')] + [(n, 88, 1) for n in ('gate_and', 'gate_or', 'gate_xor', 'gate_not', 'gate_nand', 'lamp_on', 'lamp_off', 'switch_on', 'switch_off')]: open(f'{ROOT}/art/{n}.webp', 'wb').write(webp(load(n), q, k))
ic = load('icon').convert('RGB')
for n, s in (('icon-192', 192), ('icon-512', 512), ('apple-180', 180)): ic.resize((s, s), Image.LANCZOS).save(f'{ROOT}/icons/{n}.png', optimize=False)
m = Image.new('RGB', ic.size, ic.getpixel((8, 8))); q = ic.resize((int(ic.width * .8),) * 2, Image.LANCZOS); m.paste(q, ((ic.width - q.width) // 2, ic.height - q.height)); m.resize((512, 512), Image.LANCZOS).save(f'{ROOT}/icons/maskable-512.png')
L = json.load(open(f'{VOICE}/lines.json')); L.pop('done', 0); L['welcome'] = 'Welcome to VJ Code Corner!'
b64 = lambda d: '{\n' + ',\n'.join(f'{k}:"{base64.b64encode(v).decode()}"' for k, v in d.items()) + '}'
s = open(f'{HERE}/index.src.html').read().replace('/*ART*/{}', b64(art)).replace('/*CLIPS*/{}', b64({k: open(f'{VOICE}/{k}.mp3', 'rb').read() for k in L})).replace('/*LINES*/{}', json.dumps(L, indent=1))
open(f'{ROOT}/index.html', 'w').write(s); print('index.html', len(s) // 1024, 'KB; art', sum(len(v) for v in art.values()) // 1024, 'KB', sorted(((len(v) // 1024, k) for k, v in art.items()), reverse=True)[:14])
