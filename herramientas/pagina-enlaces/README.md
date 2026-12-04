# Plantilla de página de enlaces

Una página propia para reemplazar Linktree: gratis con GitHub Pages, sin publicidad, con fondo de tu foto desenfocada, tarjeta de Instagram con fotos, canciones de Spotify, botones para compartir, código QR, animaciones, página 404 y datos para Google. Ejemplo: [cristianamad0.github.io](https://cristianamad0.github.io).

## Con Claude (lo más fácil)

Pídele a Claude: *"Crea mi página de enlaces en GitHub Pages usando la plantilla de github.com/cristianamad0/cristianamad0/tree/main/herramientas/pagina-enlaces"*, con tus enlaces, tu frase, tu foto, 5 fotos para Instagram y tus canciones de Spotify.

## A mano

1. **Crea el repositorio** `TU_USUARIO.github.io` en GitHub (público). Ese nombre exacto hace que GitHub lo publique en `https://TU_USUARIO.github.io`.
2. **Copia los archivos de `plantilla/`** a tu repositorio.
3. **Cambia tus datos** en `index.html`, `404.html`, `robots.txt` y `sitemap.xml`: busca `TU_` y `ID_CANCION_`. Al inicio de `index.html` hay una lista de qué va en cada uno. Borra los bloques de las redes que no uses.
4. **Prepara las fotos** (Python + Pillow). Recorta y quita la ubicación y los demás datos internos del celular:
   ```bash
   python3 preparar-fotos.py --avatar perfil.jpg --instagram 1.jpg 2.jpg 3.jpg 4.jpg 5.jpg --out mi-repo
   ```
5. **Genera el QR** (Node.js) y ponle tu foto en el centro:
   ```bash
   npm install qrcode
   node generar-qr.mjs https://TU_USUARIO.github.io qr-base.png
   python3 preparar-fotos.py --avatar perfil.jpg --qr qr-base.png --out mi-repo
   ```
   Escanéalo con el celular para confirmar que abre tu página.
6. **Sube todo** a la rama `main`. En uno o dos minutos la página está en línea (Settings → Pages muestra el estado).
7. **Opcional: visitas y clics.** Crea una cuenta gratis en [goatcounter.com](https://www.goatcounter.com) con el código `TU_USUARIO`.
8. **Cambia el enlace** de Linktree por el nuevo en tus redes (en Instagram: Editar perfil → Enlaces, desde la app).

## Detalles

- **Íconos:** van dentro de la página (Tabler Icons, MIT) para que carguen al instante. Para otra red, `iconos.py` te da el código del ícono.
- **Spotify:** sin sesión en el navegador suena una muestra de 30 segundos; tocando el nombre se abre completa en la app.
- **Animaciones:** se apagan solas si el celular tiene activado "Reducir movimiento".
