"""Renders the shared templates into each library folder.

Usage: LIBS_ROOT=/ruta/a/los/repos python3 render.py
"""
from pathlib import Path

import os

# Folder that holds the library clones (timeslots/, nit-colombia/, ...). Default: next to this folder.
ROOT = Path(os.environ.get("LIBS_ROOT", Path(__file__).resolve().parent.parent))
TEMPLATES = Path(__file__).resolve().parent / "templates"

SILVA = """
    <developer>
      <id>CSSM01</id>
      <name>Cristian Santiago Silva Muñoz</name>
      <url>https://github.com/CSSM01</url>
    </developer>"""

LIBS = {
    "timeslots": {
        "ARTIFACT": "timeslots",
        "REPO": "timeslots",
        "NAME": "timeslots",
        "DESCRIPTION": "Fixed-length booking slots on top of opening hours: availability, validation and conflicts. No dependencies.",
        "MODULE": "io.github.cristianamad0.timeslots",
        "COPYRIGHT": "Cristian Amado",
        "EXTRA_DEVELOPERS": "",
    },
    "wompi-java": {
        "ARTIFACT": "wompi-java",
        "REPO": "wompi-java",
        "NAME": "wompi-java",
        "DESCRIPTION": "Unofficial Java tools for Wompi Colombia: signed checkout links, webhook event verification and transaction lookup. No dependencies.",
        "MODULE": "io.github.cristianamad0.wompi",
        "COPYRIGHT": "Cristian Amado and Cristian Santiago Silva Muñoz",
        "EXTRA_DEVELOPERS": SILVA,
    },
    "festivos-colombia": {
        "ARTIFACT": "festivos-colombia",
        "REPO": "festivos-colombia",
        "NAME": "festivos-colombia",
        "DESCRIPTION": "Public holidays of Colombia (Ley Emiliani and Ley 2578 de 2026) and business-day arithmetic. No dependencies.",
        "MODULE": "io.github.cristianamad0.festivos",
        "COPYRIGHT": "Cristian Amado",
        "EXTRA_DEVELOPERS": "",
    },
    "nit-colombia": {
        "ARTIFACT": "nit-colombia",
        "REPO": "nit-colombia",
        "NAME": "nit-colombia",
        "DESCRIPTION": "Check digit (DV) of the Colombian NIT: calculation, validation and formatting. No dependencies.",
        "MODULE": "io.github.cristianamad0.nit",
        "COPYRIGHT": "Cristian Amado",
        "EXTRA_DEVELOPERS": "",
    },
}


def lib(artifact, description, module, extra_developers="", copyright="Cristian Amado", extra_licenses=""):
    return {
        "ARTIFACT": artifact,
        "REPO": artifact,
        "NAME": artifact,
        "DESCRIPTION": description,
        "MODULE": module,
        "COPYRIGHT": copyright,
        "EXTRA_DEVELOPERS": extra_developers,
        "EXTRA_LICENSES": extra_licenses,
    }


DANE_LICENSE = """
    <license>
      <name>CC BY-SA 4.0 (data file divipola.csv, from DANE)</name>
      <url>https://creativecommons.org/licenses/by-sa/4.0/</url>
      <distribution>repo</distribution>
    </license>"""

LIBS.update({
    "valor-en-letras": lib(
        "valor-en-letras",
        "Numbers and Colombian peso amounts in Spanish words (RAE grammar, notarial M/CTE style). No dependencies.",
        "io.github.cristianamad0.letras"),
    "recargos-colombia": lib(
        "recargos-colombia",
        "Colombian overtime and night, Sunday and holiday surcharges with the rules in force on each date (Ley 2101 de 2021, Ley 2466 de 2025). No dependencies.",
        "io.github.cristianamad0.recargos"),
    "divipola-colombia": lib(
        "divipola-colombia",
        "Departments and municipalities of Colombia with their DANE codes (DIVIPOLA). No dependencies.",
        "io.github.cristianamad0.divipola",
        extra_licenses=DANE_LICENSE),
    "cufe-colombia": lib(
        "cufe-colombia",
        "CUFE and CUDE of Colombian electronic invoicing (DIAN, SHA-384) and the software security code. No dependencies.",
        "io.github.cristianamad0.cufe"),
})
for values in LIBS.values():
    values.setdefault("EXTRA_LICENSES", "")


def main() -> None:
    templates = [p for p in TEMPLATES.rglob("*") if p.is_file()]
    for lib, values in LIBS.items():
        clone = ROOT / lib
        target_root = clone if (clone / ".git").exists() else ROOT / "libs" / lib
        for template in templates:
            # wompi-java is multi-module: its poms are maintained by hand.
            if lib == "wompi-java" and template.name == "pom.xml":
                continue
            text = template.read_text(encoding="utf-8")
            for key, value in values.items():
                text = text.replace("@" + key + "@", value)
            if "@" in text and any("@" + k + "@" in text for k in values):
                raise SystemExit(f"unreplaced placeholder in {template} for {lib}")
            out = target_root / template.relative_to(TEMPLATES)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
        print("rendered", lib)


if __name__ == "__main__":
    main()
