"""Imprime el <symbol> de cualquier ícono de Tabler Icons (MIT) para pegarlo en el <svg> del
inicio de index.html. Así la página no depende de un servidor externo para los íconos.

Requisitos: npm install @tabler/icons
Uso:        python3 iconos.py brand-youtube brand-x brand-whatsapp
Luego:      <svg class="icon"><use href="#i-brand-youtube"/></svg>
Lista de íconos: https://tabler.io/icons
"""
import re
import sys
from pathlib import Path

BASE = Path("node_modules/@tabler/icons/icons/outline")

for name in sys.argv[1:]:
    svg = (BASE / f"{name}.svg").read_text()
    inner = re.search(r">\s*(.*)</svg>", svg, re.S).group(1)
    inner = re.sub(r'<path stroke="none" d="M0 0h24v24H0z" fill="none"\s*/>', "", inner)
    print(f'<symbol id="i-{name}" viewBox="0 0 24 24">{" ".join(inner.split())}</symbol>')
