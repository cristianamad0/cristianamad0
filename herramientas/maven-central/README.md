# Secrets de Maven Central

`configurar-maven-central.ps1` (Windows) crea o reutiliza la llave GPG, la sube a keyserver.ubuntu.com, verifica la frase de paso y el token de Sonatype, y guarda los 4 secrets en los 8 repos Java:

`MAVEN_CENTRAL_USERNAME`, `MAVEN_CENTRAL_PASSWORD`, `GPG_PRIVATE_KEY`, `GPG_PASSPHRASE`

Lo que escribes no se muestra ni se guarda en los repos. Úsalo cuando:

- venza el token de Sonatype (genera otro en central.sonatype.com/usertoken),
- cambies la frase de la llave (`gpg --passwd <huella>`),
- crees una librería nueva (agrega su nombre en `$repos`).

```powershell
winget install --id GitHub.cli
winget install --id GnuPG.Gpg4win
powershell -ExecutionPolicy Bypass -File .\configurar-maven-central.ps1
```

En "Número de la llave" elige la que ya existe; crea una nueva solo si perdiste la frase.
