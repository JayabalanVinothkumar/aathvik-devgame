"""Writes the pictures to art/, puts the voice clips and lines into index.html and the list of pictures into sw.js.
   python build.py  (needs pillow, numpy). Pictures come from out/ (run stage.py first), clips from voice/."""
import json, base64, io, os, re
import numpy as np
from PIL import Image, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('ROOT', os.path.dirname(HERE)); OUT = os.path.join(HERE, 'out')
VOICE = os.environ.get('VOICE', os.path.join(HERE, 'voice')); SCANS = os.environ.get('SCANS', os.path.join(HERE, 'assets'))
LIGHT = {'board_cave': .8, 'board_vault': .85, 'board_bay': .92, 'board_dock': .8, 'board_ice': .85, 'board_village': .85, 'puff': 1.2, 'lamp_off': 1.7}
def load(n):
    im = Image.open(f'{OUT}/{n}.png').convert('RGBA'); a = im.getchannel('A'); rgb = im.convert('RGB')
    if n in LIGHT: rgb = ImageEnhance.Brightness(rgb).enhance(LIGHT[n])
    if not n.startswith(('sky', 'bank', 'puff')): rgb = ImageEnhance.Color(rgb).enhance(1.14)
    im = rgb.convert('RGBA'); im.putalpha(a); return im
def webp(im, q=82, k=1):
    if k != 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    if im.getextrema()[3][0] == 255: im = im.convert('RGB')
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6, alpha_quality=86); return b.getvalue()
POSES = ['idle', 'blink', 'talk', 'wave1', 'wave2', 'walk1', 'walk2', 'cheer']
places = ['harbour', 'lantern', 'temple', 'lighthouse', 'castle', 'ship', 'whirl', 'mill', 'volcano', 'studio', 'penguinbay', 'crane', 'workshop', 'icevillage', 'garage', 'observatory', 'icepalace', 'foxden', 'pyramid', 'bazaar', 'drumtent', 'oasis', 'wisdom']
# ---------- the map, the trails and the camp: art/map ----------
art = {n: webp(load(n), 82) for n in places + ['tree', 'swirl', 'blades', 'bank1', 'bank2', 'hill1', 'hill2', 'hill3', 'puff', 'fern', 'pine', 'drift', 'quiver', 'dune', 'pad', 'tent', 'play', 'title', 'stone_done', 'stone_open', 'stone_shut', 'star_on', 'star_off'] + ['prize_' + p for p in places if p != 'studio']}
def land(i):  # the water in a slice melts into the open sea behind it
    im = load(f'island{i}'); a = np.asarray(im).copy(); a[:, :, 3] = (a[:, :, 3] * np.clip(np.arange(a.shape[0]) / (75 * 1.5), 0, 1)[:, None] ** 1.5).astype('uint8')
    soft = a[:, :, 3] < 250; w = np.array([1, 3, 5]) / 6  # neighbours overlap by 3 pixels
    for x, f in [(slice(0, 3), w)] * (i > 0) + [(slice(-3, None), 1 - w)] * (i < 19): a[:, x, 3] = np.where(soft[:, x], a[:, x, 3] * f, a[:, x, 3])
    return Image.fromarray(a)
art |= {f'island{i}': webp(land(i), 76) for i in range(20)} | {'sea': webp(load('sea'), 74), 'board_camp': webp(load('board_camp'), 70)}
sky = load('sky'); h = sky.width // 2; art |= {f'sky{i}': webp(sky.crop((i * h, 0, (i + 1) * h, sky.height)), 84) for i in (0, 1)}
f = [load('juno_' + p) for p in POSES]; w, h = f[0].size; strip = Image.new('RGBA', (w * 8, h))
for i, im in enumerate(f): strip.paste(im, (i * w, 0))
art['juno'] = webp(strip, 84, .78)
for n, t, k in (('sand', 'gravelly_sand', 1.25), ('snowtex', 'snow_02', 1.0)): art[n] = webp(ImageEnhance.Brightness(Image.open(f'{SCANS}/tex/{t}_diff.jpg').convert('RGB').resize((512, 512), Image.LANCZOS)).enhance(k).convert('RGBA'), 74)
# ---------- the game pages: art ----------
game = {n: webp(load(n), q, k) for n, q, k in [('boat_top', 86, .8), ('juno_cheer', 86, .72), ('star_on', 86, 1), ('star_off', 86, 1), ('fishy', 86, .8), ('goal', 86, .8), ('hut', 86, .8)] + [('board_' + b, 72, 1) for b in ('bay', 'cave', 'vault', 'ice', 'dock', 'village', 'sand', 'tomb', 'mosaic', 'velvet', 'oasis', 'wisdom')] + [('fox', 86, .8)] + [(f'penguin_{h}{d}', 86, .9) for h in 'ab' for d in 'nesw'] + [(n, 84, .9) for n in ('tile_ice', 'tile_red', 'tile_yellow', 'tile_blue', 'tile_block', 'crate_wood', 'crate_blue', 'crate_red')] + [(n, 88, 1) for n in ('gate_and', 'gate_or', 'gate_xor', 'gate_not', 'gate_nand', 'lamp_on', 'lamp_off', 'switch_on', 'switch_off')]}
oak = Image.open(f'{SCANS}/tex/oak_wood_planks_diff.jpg').convert('RGB').resize((768, 768), Image.LANCZOS); game['panel'] = webp(Image.blend(oak, Image.new('RGB', oak.size, '#f3e6cd'), .62).convert('RGBA'), 72)
game['wood'] = webp(ImageEnhance.Brightness(Image.open(f'{SCANS}/tex/wood_table_001_diff.jpg').convert('RGB').resize((640, 640), Image.LANCZOS)).enhance(1.9).convert('RGBA'), 70)
os.makedirs(f'{ROOT}/art/map', exist_ok=True); os.makedirs(f'{ROOT}/icons', exist_ok=True)
for d, s in (('art/', game), ('art/map/', art)):
    for n, v in s.items(): open(f'{ROOT}/{d}{n}.webp', 'wb').write(v)
sw = open(f'{ROOT}/sw.js').read(); sw = re.sub(r'const ART = .*?;\n', 'const ART = ' + json.dumps(sorted(game) + ['map/' + n for n in sorted(art)]) + ';\n', sw); open(f'{ROOT}/sw.js', 'w').write(sw)
ic = load('icon').convert('RGB')
for n, s in (('icon-192', 192), ('icon-512', 512), ('apple-180', 180)): ic.resize((s, s), Image.LANCZOS).save(f'{ROOT}/icons/{n}.png', optimize=False)
m = Image.new('RGB', ic.size, ic.getpixel((8, 8))); q = ic.resize((int(ic.width * .8),) * 2, Image.LANCZOS); m.paste(q, ((ic.width - q.width) // 2, ic.height - q.height)); m.resize((512, 512), Image.LANCZOS).save(f'{ROOT}/icons/maskable-512.png')
L = json.load(open(f'{VOICE}/lines.json')); L.pop('done', 0); L['welcome'] = 'Welcome to VJ Code Corner!'
b64 = lambda d: '{\n' + ',\n'.join(f'{k}:"{base64.b64encode(v).decode()}"' for k, v in d.items()) + '}'
s = open(f'{HERE}/index.src.html').read().replace('/*CLIPS*/{}', b64({k: open(f'{VOICE}/{k}.mp3', 'rb').read() for k in L})).replace('/*LINES*/{}', json.dumps(L, indent=1))
open(f'{ROOT}/index.html', 'w').write(s); print('index.html', len(s) // 1024, 'KB; map', sum(len(v) for v in art.values()) // 1024, 'KB; games', sum(len(v) for v in game.values()) // 1024, 'KB', sorted(((len(v) // 1024, k) for k, v in (art | game).items()), reverse=True)[:14])
