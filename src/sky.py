"""Cuts the sky picture for the map out of a Poly Haven sky photo.  python sky.py"""
import os; os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
import bpy, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); im = bpy.data.images.load(os.environ.get('SCANS', HERE + '/assets') + '/hdri/kloofendal_48d_partly_cloudy_puresky.hdr'); w, h = im.size; a = np.empty(w * h * 4, 'f'); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[:, :, :3]
a = a[h // 2 + 6:h // 2 + 6 + int(h * 41 / 180)][::-1]; print(w, h, a.shape, np.percentile(a, [5, 50, 95, 99.9]))
b = np.clip(a * 1.25, 0, None); b = b * (1 + b / 9) / (1 + b); b = np.clip(b * 1.32, 0, 1) ** (1 / 2.2); g = b.mean(2, keepdims=True); b = np.clip(g + (b - g) * 1.25, 0, 1); Image.fromarray((b * 255).astype('uint8')).save(HERE + '/out/skyall.png')

# the strip behind the map, and two loose clouds for the opening screen
S = Image.open(HERE + '/out/skyall.png').convert('RGB'); S.resize((5010, 570), Image.LANCZOS).save(HERE + '/out/sky.png')
def cloud(n, box):
    from scipy import ndimage as nd
    a = np.asarray(S.crop(box)).astype('f') / 255; mx, mn = a.max(2), a.min(2); k = np.clip((.33 - (mx - mn) / mx) / .2, 0, 1); lab, c = nd.label(k > .2); big = lab == 1 + np.argmax(nd.sum(k, lab, range(1, c + 1)))
    k = nd.gaussian_filter(k * nd.binary_dilation(big, iterations=5), .8); h, w = k.shape; y, x = np.mgrid[0:h, 0:w]; k *= np.clip(np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) / 24, 0, 1)
    sky = np.median(a[k < .02], 0); f = np.clip((a - sky * (1 - k[..., None])) / np.clip(k[..., None], .15, 1), 0, 1); g = f.mean(2, keepdims=True); f = np.clip((g + (f - g) * .4) * 1.17, 0, 1)
    Image.fromarray((np.dstack([f, k]) * 255).astype('uint8')).save(f'{HERE}/out/{n}.png')
if __name__ == '__main__': cloud('bank1', (1390, 40, 2290, 440)); cloud('bank2', (2700, 60, 3680, 510))
