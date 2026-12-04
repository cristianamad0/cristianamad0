// Genera el código QR base de la página (sin foto). Después, preparar-fotos.py --qr le pone la foto en el centro.
// Requisitos: Node.js y el paquete qrcode (npm install qrcode).
// Uso: node generar-qr.mjs https://TU_USUARIO.github.io qr-base.png
import QRCode from 'qrcode';

const [url, out = 'qr-base.png'] = process.argv.slice(2);
if (!url) {
  console.error('Uso: node generar-qr.mjs https://TU_USUARIO.github.io qr-base.png');
  process.exit(1);
}
// Corrección de errores alta (H): permite tapar el centro con la foto y que se siga leyendo.
await QRCode.toFile(out, url, { errorCorrectionLevel: 'H', width: 1024, margin: 2 });
console.log(`${out} listo para ${url}`);
