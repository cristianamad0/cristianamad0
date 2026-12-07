# Herramientas

Lo que uso para mantener mis librerías y mi página de enlaces. Nada de esto tiene claves ni datos sensibles: los tokens y la llave GPG viven solo en los *secrets* de cada repositorio.

| Carpeta | Para qué sirve |
| --- | --- |
| [`librerias/`](librerias/) | Plantillas compartidas de las 9 librerías Java (pom, CI, publicación, Dependabot) y un script para probarlas sin Maven. |
| [`maven-central/`](maven-central/) | Script de Windows que configura la llave GPG y los secrets de Maven Central en uno o varios repos. La versión para cualquier persona está en [plantilla-maven-central](https://github.com/cristianamad0/plantilla-maven-central). |
| [`pagina-enlaces/`](pagina-enlaces/) | Plantilla de la página de enlaces (como [cristianamad0.github.io](https://cristianamad0.github.io)) para que cualquiera haga la suya, y scripts para las fotos y el QR. |
| [`perfil-github/`](perfil-github/) | Plantilla del README de perfil de GitHub. |

## Repos

| Repo | Qué es | Dónde se publica |
| --- | --- | --- |
| timeslots, festivos-colombia, nit-colombia, valor-en-letras, recargos-colombia, divipola-colombia, cufe-colombia, prestaciones-colombia | Librerías Java | Maven Central (`io.github.cristianamad0`) |
| wompi-java | Librería Java + starter de Spring Boot (con [@CSSM01](https://github.com/CSSM01)) | Maven Central |
| colombia-mcp | Servidor MCP | npm y registro oficial de MCP |
| plantilla-maven-central | Plantilla de GitHub para publicar librerías Java | — (se usa con *Use this template*) |
| cristianamad0.github.io | Página de enlaces | GitHub Pages. Versión anterior en la rama `respaldo-v1` |
| cristianamad0 | README del perfil y esta carpeta | — |

## Sacar una versión nueva

1. Cambia la versión (`pom.xml`, o `package.json` y `server.json` en colombia-mcp) y anota el cambio en `CHANGELOG.md`.
2. Sube a `main` y espera el CI en verde.
3. Crea el release: `gh release create vX.Y.Z -R cristianamad0/REPO --target main --title vX.Y.Z --notes "..."`.
4. Java: en [central.sonatype.com → Deployments](https://central.sonatype.com/publishing/deployments) dale **Publish**. npm y MCP se publican solos.

Pendiente fijo: cada enero, agregar el salario mínimo y el auxilio de transporte del año nuevo en recargos-colombia (`MinimumWage`), prestaciones-colombia (`WageParameters`) y colombia-mcp (`src/lib/wages.ts`).
