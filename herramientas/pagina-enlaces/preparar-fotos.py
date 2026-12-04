"""Prepara las imágenes de la página de enlaces y les quita los datos internos
(ubicación, fecha, modelo del celular) antes de publicarlas.

Requisitos: Python 3 y Pillow (pip install pillow).

Uso:
  python3 preparar-fotos.py --avatar perfil.jpg --instagram 1.jpg 2.jpg 3.jpg 4.jpg 5.jpg --out ../plantilla
  python3 preparar-fotos.py --qr qr-base.png --avatar perfil.jpg --out ../plantilla   # solo el QR

Crea en --out:
  avatar.png (400x400), apple-touch-icon.png (180x180), preview.png (1200x630),
  ig-1.jpg (600x800, la grande) e ig-2.jpg ... ig-5.jpg (400x400),
  qr.png si pasas --qr (el código generado con generar-qr.mjs, con tu foto en el centro).

Los recortes son centrados. Si una cara queda cortada, pasa --foco con un valor por foto
de Instagram entre 0 (arriba) y 1 (abajo), por ejemplo: --foco 0.5 0.35 0.2 0.75 0.5
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps


def load(path):
    """Opens a photo with the right orientation and without its metadata."""
    return ImageOps.exif_transpose(Image.open(path)).convert("RGB")


def crop(im, ratio_w, ratio_h, focus=0.5):
    w, h = im.size
    if w * ratio_h > h * ratio_w:        # too wide: cut the sides
        tw, th = h * ratio_w // ratio_h, h
        left, top = (w - tw) // 2, 0
    else:                                # too tall: cut top and bottom around the focus
        tw, th = w, w * ratio_h // ratio_w
        left, top = 0, int((h - th) * focus)
    return im.crop((left, top, left + tw, top + th))


def save_jpg(im, path):
    im.save(path, "JPEG", quality=82, optimize=True, progressive=True)   # sin EXIF


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--avatar")
    ap.add_argument("--instagram", nargs="*", default=[])
    ap.add_argument("--foco", nargs="*", type=float, default=[])
    ap.add_argument("--qr")
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    avatar = None
    if a.avatar:
        avatar = crop(load(a.avatar), 1, 1).resize((400, 400), Image.LANCZOS)
        avatar.save(out / "avatar.png", optimize=True)
        avatar.resize((180, 180), Image.LANCZOS).save(out / "apple-touch-icon.png", optimize=True)
        # Vista previa al compartir: la foto centrada sobre una versión desenfocada de sí misma
        bg = avatar.resize((1200, 1200), Image.LANCZOS).filter(ImageFilter.GaussianBlur(60))
        preview = crop(bg, 1200, 630).resize((1200, 630))
        preview.paste(avatar.resize((560, 560), Image.LANCZOS), (320, 35))
        preview.save(out / "preview.png", optimize=True)
        print("avatar.png, apple-touch-icon.png, preview.png")

    for n, path in enumerate(a.instagram[:5], 1):
        focus = a.foco[n - 1] if n - 1 < len(a.foco) else 0.5
        im = load(path)
        if n == 1:
            save_jpg(crop(im, 3, 4, focus).resize((600, 800), Image.LANCZOS), out / "ig-1.jpg")
        else:
            save_jpg(crop(im, 1, 1, focus).resize((400, 400), Image.LANCZOS), out / f"ig-{n}.jpg")
        print(f"ig-{n}.jpg")

    if a.qr:
        if avatar is None:
            raise SystemExit("Para el QR con foto pasa también --avatar")
        qr = Image.open(a.qr).convert("RGB")
        size = qr.size[0]
        d = int(size * 0.22)                         # la foto ocupa ~22%: el QR se sigue leyendo
        pad = int(d * 0.12)
        ring = Image.new("RGB", (d + 2 * pad, d + 2 * pad), "white")
        mask_ring = Image.new("L", ring.size, 0)
        ImageDraw.Draw(mask_ring).ellipse((0, 0, ring.size[0] - 1, ring.size[1] - 1), fill=255)
        mask_av = Image.new("L", (d, d), 0)
        ImageDraw.Draw(mask_av).ellipse((0, 0, d - 1, d - 1), fill=255)
        ring.paste(avatar.resize((d, d), Image.LANCZOS), (pad, pad), mask_av)
        qr.paste(ring, ((size - ring.size[0]) // 2, (size - ring.size[1]) // 2), mask_ring)
        qr.save(out / "qr.png", optimize=True)
        print("qr.png (escanéalo con el celular para confirmar que funciona)")


if __name__ == "__main__":
    main()
