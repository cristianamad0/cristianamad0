# Plantillas de las librerías Java

Las 8 librerías comparten el mismo `pom.xml`, workflows, Dependabot, licencia y guías. Se editan aquí una vez y se copian a todas.

- `templates/`: los archivos compartidos, con marcadores (`@ARTIFACT@`, `@DESCRIPTION@`, `@MODULE@`...).
- `render.py`: copia las plantillas a cada repo con sus datos. La lista de librerías y sus datos está al inicio del archivo. wompi-java tiene sus `pom.xml` aparte (es multimódulo): solo recibe workflows y guías.
- `check.sh`: compila para Java 17, corre las pruebas con un JUnit mínimo (`junit-stub/`, `runner/`) y revisa el javadoc, todo sin Maven. Útil cuando no hay acceso a Maven Central; el CI de GitHub sigue siendo la prueba real.

## Uso

```bash
# Con los repos clonados uno al lado del otro en ~/repos
LIBS_ROOT=~/repos python3 render.py      # aplica las plantillas
./check.sh ~/repos/festivos-colombia     # prueba una librería sin Maven
```

Después revisa `git diff` en cada repo, sube los cambios y espera el CI.
