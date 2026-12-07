# Secrets de Maven Central

`configurar-maven-central.ps1` (Windows) crea o reutiliza la llave GPG, la sube a keyserver.ubuntu.com, verifica la frase de paso y el token de Sonatype, y guarda los 4 secrets en los repos que le digas:

`MAVEN_CENTRAL_USERNAME`, `MAVEN_CENTRAL_PASSWORD`, `GPG_PRIVATE_KEY`, `GPG_PASSPHRASE`

Lo que escribes no se muestra ni se guarda en los repos. Úsalo cuando:

- crees una librería nueva (solo ese repo),
- venza el token de Sonatype (genera otro en central.sonatype.com/usertoken y pásalo a todos),
- cambies la frase de la llave (`gpg --passwd <huella>`): los repos que no actualices siguen funcionando con la frase vieja, porque guardan la llave exportada con ella.

```powershell
winget install --id GitHub.cli
winget install --id GnuPG.Gpg4win

# Un repo
powershell -ExecutionPolicy Bypass -File .\configurar-maven-central.ps1 -Repos prestaciones-colombia

# Todos los repos Java
powershell -ExecutionPolicy Bypass -File .\configurar-maven-central.ps1 -Repos timeslots,wompi-java,festivos-colombia,nit-colombia,valor-en-letras,recargos-colombia,divipola-colombia,cufe-colombia,prestaciones-colombia
```

En "Número de la llave" elige la que ya existe y escribe la frase que tiene hoy; crea una nueva solo si perdiste la frase.

La misma versión, para cualquier persona y con la guía completa, está en [plantilla-maven-central](https://github.com/cristianamad0/plantilla-maven-central).
