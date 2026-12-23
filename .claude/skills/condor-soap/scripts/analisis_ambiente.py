"""Análisis del ambiente Condor de un cliente por SOAP (solo lectura).

Genera en output/analisis-ambiente/<cliente>-<fecha>/:
  resumen.md, documentos.csv (documentos controlados) y plantillas.csv
  (cada plantilla con su estado y cantidad de registros).

Uso: python analisis_ambiente.py --cliente jktic
Las credenciales salen de .claude/skills/<cliente>-company/.env.
"""
from __future__ import annotations

import argparse
import re
import csv
import html
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from condor_soap import CondorError, CondorSession, load_client_config

PROJECT_ROOT = Path(__file__).resolve().parents[4]


def retry(call, attempts: int = 3):
    """Reintenta una lectura ante fallos pasajeros de red."""
    for attempt in range(1, attempts + 1):
        try:
            return call()
        except Exception:
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)


def list_all(condor: CondorSession, module: str, order_by: str) -> list[dict[str, str]]:
    """Todos los registros no borrados de un módulo, paginando."""
    rows: dict[str, dict[str, str]] = {}
    offset = 0
    while True:
        result = retry(lambda: condor.service.get_entry_list(
            condor.session_id, module, "", order_by, offset, [], 500, 0))
        entries = result.entry_list or []
        for entry in entries:
            row = {k: html.unescape(v) for k, v in condor.entry_to_dict(entry).items()}
            rows[row["id"]] = row
        if not len(entries) or result.next_offset <= offset:
            return list(rows.values())
        offset = result.next_offset


def count(condor: CondorSession, module: str, query: str = "") -> int:
    return retry(lambda: condor.service.get_entries_count(
        condor.session_id, module, query, 0)).result_count


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def status_table(rows: list[dict]) -> list[str]:
    totals = Counter(row.get("estado") or "(sin estado)" for row in rows)
    return ["| Estado | Cantidad |", "|---|---|",
            *[f"| {name} | {qty} |" for name, qty in totals.most_common()]]


def build_contexto(client: str, summary: str) -> str:
    """Contexto listo para pegar en Condor: un solo bloque pre, sin < ni > sueltos."""
    match = re.search(r"Fecha: (\d{4}-\d{2}-\d{2})", summary)
    day = match.group(1) if match else datetime.now().strftime("%Y-%m-%d")
    body = summary.split("\n", 1)[1].strip()
    body = re.sub(r"^## ", "### ", body, flags=re.M).replace("<", "{").replace(">", "}")
    return (f"<pre>\n# Analisis {client} {day}\n"
            f"Vigencia: {day} (los conteos cambian; para datos al día repetir el análisis)\n"
            f"Fuente: SOAP de {client}, solo lectura (instrucción Análisis de Ambiente Cliente)\n\n"
            f"{body}\n</pre>\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cliente", required=True, help="p. ej. jktic (skill jktic-company)")
    parser.add_argument("--contexto-desde", metavar="CARPETA",
                        help="solo generar contexto.md desde el resumen.md de una carpeta existente")
    args = parser.parse_args()
    client = args.cliente.removesuffix("-company")
    if args.contexto_desde:
        folder = Path(args.contexto_desde)
        text = build_contexto(client, (folder / "resumen.md").read_text(encoding="utf-8"))
        (folder / "contexto.md").write_text(text, encoding="utf-8")
        print(f"OK: {folder / 'contexto.md'} ({len(text)} caracteres)")
        return 0
    started = datetime.now()
    try:
        with CondorSession(load_client_config(f"{client}-company"), timeout=120) as condor:
            documents = list_all(condor, "jkd_documents", "jkd_documents.codigo")
            documents_total = count(condor, "jkd_documents")
            templates = list_all(condor, "jkrg_templates", "jkrg_templates.name")
            templates_total = count(condor, "jkrg_templates")
            registers_before = count(condor, "jkrg_registers")
            for index, template in enumerate(templates, 1):
                template_id = template["id"].replace("'", "")
                template["registros"] = count(
                    condor, "jkrg_registers", f"jkrg_registers.jkrg_template_id = '{template_id}'")
                if index % 100 == 0:
                    print(f"  {index}/{len(templates)} plantillas contadas", flush=True)
            orphans = count(condor, "jkrg_registers",
                            "(jkrg_registers.jkrg_template_id IS NULL "
                            "OR jkrg_registers.jkrg_template_id = '')")
            deleted_templates = count(
                condor, "jkrg_registers",
                "jkrg_registers.jkrg_template_id <> '' AND jkrg_registers.jkrg_template_id NOT IN "
                "(SELECT jkrg_templates.id FROM jkrg_templates WHERE jkrg_templates.deleted = 0)")
            registers_total = count(condor, "jkrg_registers")
    except CondorError as exc:
        print(f"FALLO: {exc}")
        return 1

    out = PROJECT_ROOT / "output" / "analisis-ambiente" / f"{client}-{started:%Y-%m-%d}"
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "documentos.csv", documents,
              ["codigo", "name", "tipo", "version", "estado", "fecha_publicacion", "id"])
    write_csv(out / "plantillas.csv", sorted(templates, key=lambda t: -t["registros"]),
              ["codigo", "name", "version", "estado", "registros", "id"])

    by_template = sum(t["registros"] for t in templates)
    difference = registers_total - by_template - orphans - deleted_templates
    by_status = Counter()
    for template in templates:
        by_status[template.get("estado") or "(sin estado)"] += template["registros"]
    lines = [
        f"# Análisis de ambiente: {client}",
        "",
        f"Fecha: {started:%Y-%m-%d %H:%M}. Fuente: SOAP, solo lectura. "
        "Los conteos reflejan lo que puede ver el usuario SOAP.",
        "",
        f"## Documentos controlados: {len(documents)}", "", *status_table(documents),
        "", "Activos = Activo. Inactivos = Obsoleto.",
        "", f"## Plantillas: {len(templates)}", "", *status_table(templates),
        "", f"## Registros: {registers_total}", "",
        "| Estado de la plantilla | Registros |", "|---|---|",
        *[f"| {name} | {qty} |" for name, qty in by_status.most_common()],
        f"| (sin plantilla) | {orphans} |",
        f"| (plantilla eliminada) | {deleted_templates} |",
        "", f"Plantillas sin registros: {sum(1 for t in templates if not t['registros'])}",
        "", "## 20 plantillas con más registros", "",
        "| Plantilla | Estado | Registros |", "|---|---|---|",
        *[f"| {t['name'].replace('|', '/')} | {t.get('estado', '')} | {t['registros']} |"
          for t in sorted(templates, key=lambda t: -t["registros"])[:20]],
        "", "## Controles", "",
        f"- Documentos listados {len(documents)} de {documents_total}.",
        f"- Plantillas listadas {len(templates)} de {templates_total}.",
        f"- Registros: {by_template} por plantilla + {orphans} sin plantilla + {deleted_templates} de plantillas eliminadas; "
        f"diferencia con el total: {difference}.",
        f"- Total de registros al iniciar: {registers_before}; al terminar: {registers_total}.",
    ]
    (out / "resumen.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "contexto.md").write_text(build_contexto(client, "\n".join(lines)), encoding="utf-8")
    minutes = (datetime.now() - started).total_seconds() / 60
    print(f"OK en {minutes:.1f} min: {out}")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
