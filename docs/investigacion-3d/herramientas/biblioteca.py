"""Migrate and render the research library without external dependencies."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^\| ([A-Z]+-\d{3}) \| (.*?) \| (.*?) \| (.*?) \|$")
SOURCE_HEADING = re.compile(r"^### ([A-Z]\d+)$")
SOURCE_LINE = re.compile(r"^\[([^\]]+)\]\((https?://[^)]+)\)(.*)$")
SOURCE_LINK = re.compile(r"\[([A-Z]\d+)\]\(\.\./fuentes\.md#([a-z]\d+)\)")
TOKEN = re.compile(r"\{\{(FICHA|FUENTE):([A-Z0-9-]+)\}\}")


def extraer(documentos: dict[str, str]) -> tuple[dict[str, list[dict[str, Any]]], dict[str, str]]:
    fichas: list[dict[str, Any]] = []
    fuentes: list[dict[str, Any]] = []
    plantillas: dict[str, str] = {}
    for nombre, contenido in sorted(documentos.items()):
        lineas = contenido.splitlines(keepends=True)
        reemplazos: list[str] = []
        fuente_actual = None
        for linea in lineas:
            fin = "\n" if linea.endswith("\n") else ""
            texto = linea.rstrip("\r\n")
            cabecera = SOURCE_HEADING.fullmatch(texto) if nombre == "fuentes.md" else None
            if cabecera:
                fuente_actual = cabecera.group(1)
            entrada = SOURCE_LINE.fullmatch(texto) if fuente_actual else None
            if entrada:
                fecha = re.match(r" — (\d{4}-\d{2}-\d{2});", entrada.group(3))
                if not fecha:
                    fecha = re.search(r"\b(?:consulta|consultado) (\d{4}-\d{2}-\d{2})", entrada.group(3))
                fechas = [fecha.group(1)] if fecha else []
                prefijo, numero = fuente_actual[0], int(fuente_actual[1:])
                if 1 <= numero <= {"O": 19, "C": 7, "M": 10}.get(prefijo, 0):
                    fechas.insert(0, "2026-12-01")
                if fuente_actual in ("O01", "O07", "C01", "M01"):
                    fechas.append("2026-12-02")
                fuentes.append({
                    "version_esquema": 1, "id": fuente_actual, "titulo": entrada.group(1),
                    "url": entrada.group(2), "nota": entrada.group(3),
                    "fechas_consulta": list(dict.fromkeys(fechas)),
                    "fecha_publicacion": None, "revision": None, "formato": None,
                    "derivadas_de": None, "intereses": None,
                })
                reemplazos.append("{{FUENTE:" + fuente_actual + "}}" + fin)
                fuente_actual = None
                continue
            fila = ROW.fullmatch(texto) if nombre.startswith("temas/") else None
            if fila:
                identificador, condicion, accion, referencias = fila.groups()
                grado = "C" if referencias.startswith("C: ") else "D"
                if grado == "C":
                    referencias = referencias[3:]
                enlaces = list(SOURCE_LINK.finditer(referencias))
                if not enlaces or any(m.group(1).lower() != m.group(2) for m in enlaces):
                    raise ValueError(f"Referencias inválidas en {identificador}")
                if SOURCE_LINK.sub("", referencias).replace(",", "").strip():
                    raise ValueError(f"Texto de fuente no reconocido en {identificador}")
                fichas.append({
                    "version_esquema": 1, "id": identificador, "documento": nombre, "condicion": condicion,
                    "accion": accion, "grado_heredado": grado, "estado": "aceptada",
                    "evidencias": ["EV-" + m.group(1) for m in enlaces],
                    "aplicabilidad": None, "sucesor": None,
                })
                reemplazos.append("{{FICHA:" + identificador + "}}" + fin)
                continue
            reemplazos.append(linea)
        if fuente_actual:
            raise ValueError(f"Falta entrada de fuente {fuente_actual}")
        plantillas[nombre] = "".join(reemplazos)
    fichas.append({
        "version_esquema": 1, "id": "ACC-002", "documento": "temas/accesorios.md", "condicion": None,
        "accion": None, "grado_heredado": None, "estado": "retirada",
        "evidencias": [], "aplicabilidad": None, "sucesor": "VEL-010",
    })
    evidencias = [{
        "version_esquema": 1, "id": "EV-" + fuente["id"], "fuentes": [fuente["id"]],
        "tipo": "referencia_heredada", "estado": "aceptada",
        "localizador": None, "afirmacion": None, "condiciones": None, "mediciones": None,
        "limites": None, "discrepancias": None,
    } for fuente in fuentes]
    return {"fuentes": fuentes, "evidencias": evidencias, "fichas": fichas}, plantillas


def indexar(registros: list[dict[str, Any]], clase: str) -> dict[str, dict[str, Any]]:
    resultado = {}
    for registro in registros:
        identificador = registro["id"]
        if registro.get("version_esquema") != 1:
            raise ValueError(f"Versión de esquema inválida en {clase}: {identificador}")
        if not isinstance(identificador, str) or not identificador or identificador in resultado:
            raise ValueError(f"ID inválido o duplicado en {clase}: {identificador}")
        resultado[identificador] = registro
    return resultado


def renderizar(datos: dict[str, list[dict[str, Any]]], plantillas: dict[str, str]) -> dict[str, str]:
    fuentes = indexar(datos["fuentes"], "fuentes")
    evidencias = indexar(datos["evidencias"], "evidencias")
    fichas = indexar(datos["fichas"], "fichas")
    usados: Counter[tuple[str, str]] = Counter()
    if "ACC-002" not in fichas or fichas["ACC-002"]["estado"] != "retirada":
        raise ValueError("ACC-002 debe permanecer retirado")
    for fuente in fuentes.values():
        if not re.fullmatch(r"[A-Z]\d+", fuente["id"]):
            raise ValueError(f"ID de fuente inválido: {fuente['id']}")
        derivadas = fuente["derivadas_de"]
        if derivadas is not None and (
            not isinstance(derivadas, list)
            or any(i not in fuentes or i == fuente["id"] for i in derivadas)
        ):
            raise ValueError(f"Fuente de origen inválida en {fuente['id']}")
    for evidencia in evidencias.values():
        if not re.fullmatch(r"EV-[A-Z0-9-]+", evidencia["id"]):
            raise ValueError(f"ID de evidencia inválido: {evidencia['id']}")
        if not evidencia["fuentes"] or any(i not in fuentes for i in evidencia["fuentes"]):
            raise ValueError(f"Fuente ausente en {evidencia['id']}")
        if evidencia["estado"] not in ("aceptada", "provisional", "contradicha", "retirada"):
            raise ValueError(f"Estado inválido en {evidencia['id']}")
    for ficha in fichas.values():
        if not re.fullmatch(r"[A-Z]+-\d{3}", ficha["id"]):
            raise ValueError(f"ID de ficha inválido: {ficha['id']}")
        if ficha["estado"] == "retirada":
            if ficha["sucesor"] not in fichas or fichas[ficha["sucesor"]]["estado"] != "aceptada":
                raise ValueError(f"Sucesor inválido en {ficha['id']}")
            continue
        if ficha["estado"] != "aceptada" or ficha["grado_heredado"] not in ("D", "C"):
            raise ValueError(f"Estado o grado inválido en {ficha['id']}")
        if not ficha["evidencias"] or any(i not in evidencias for i in ficha["evidencias"]):
            raise ValueError(f"Evidencia ausente en {ficha['id']}")
        if any(evidencias[i]["estado"] != "aceptada" for i in ficha["evidencias"]):
            raise ValueError(f"Evidencia no aceptada en ficha vigente: {ficha['id']}")
        if len((ficha["condicion"] + " " + ficha["accion"]).split()) > 35:
            raise ValueError(f"Ficha demasiado larga: {ficha['id']}")
        if any("|" in ficha[campo] or "\n" in ficha[campo] for campo in ("condicion", "accion")):
            raise ValueError(f"Tabla inválida en {ficha['id']}")

    def sustituir(match: re.Match[str], nombre: str) -> str:
        tipo, identificador = match.groups()
        usados[(tipo, identificador)] += 1
        if tipo == "FUENTE":
            fuente = fuentes[identificador]
            return f"[{fuente['titulo']}]({fuente['url']}){fuente['nota']}"
        ficha = fichas[identificador]
        if ficha["estado"] != "aceptada" or ficha["documento"] != nombre:
            raise ValueError(f"Ficha en plantilla incorrecta: {identificador}")
        ids = list(dict.fromkeys(
            fuente for eid in ficha["evidencias"] for fuente in evidencias[eid]["fuentes"]
        ))
        enlaces = ", ".join(f"[{i}](../fuentes.md#{i.lower()})" for i in ids)
        grado = "C: " if ficha["grado_heredado"] == "C" else ""
        return f"| {identificador} | {ficha['condicion']} | {ficha['accion']} | {grado}{enlaces} |"

    resultado = {
        nombre: TOKEN.sub(lambda match: sustituir(match, nombre), plantilla)
        for nombre, plantilla in plantillas.items()
    }
    esperados = {("FUENTE", identificador) for identificador in fuentes}
    esperados.update(("FICHA", i) for i, f in fichas.items() if f["estado"] == "aceptada")
    if set(usados) != esperados or any(cantidad != 1 for cantidad in usados.values()):
        raise ValueError("Las plantillas no contienen exactamente una vez cada ficha y fuente")
    return resultado


def escribir_jsonl(ruta: Path, registros: list[dict[str, Any]]) -> None:
    texto = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in registros)
    ruta.write_text(texto, encoding="utf-8", newline="\n")


def cargar_jsonl(ruta: Path) -> list[dict[str, Any]]:
    registros = []
    for numero, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        try:
            registro = json.loads(linea)
        except json.JSONDecodeError as error:
            raise ValueError(f"{ruta}:{numero}: {error}") from error
        if not isinstance(registro, dict):
            raise ValueError(f"{ruta}:{numero}: se esperaba un objeto")
        registros.append(registro)
    return registros


def inicializar(raiz: Path) -> None:
    datos_dir, plantillas_dir = raiz / "datos", raiz / "plantillas"
    if datos_dir.exists() or plantillas_dir.exists():
        raise FileExistsError("Ya existen datos o plantillas; no se sobrescriben")
    rutas = [raiz / "fuentes.md", *sorted((raiz / "temas").glob("*.md"))]
    documentos = {ruta.relative_to(raiz).as_posix(): ruta.read_text(encoding="utf-8") for ruta in rutas}
    datos, plantillas = extraer(documentos)
    if renderizar(datos, plantillas) != documentos:
        raise ValueError("La migración no reproduce los documentos originales")
    if len(datos["fuentes"]) != 115 or len(datos["fichas"]) != 303:
        raise ValueError("La base ha cambiado; revisar antes de migrar")
    datos_dir.mkdir()
    plantillas_dir.mkdir()
    for nombre, registros in datos.items():
        escribir_jsonl(datos_dir / f"{nombre}.jsonl", registros)
    for nombre, texto in plantillas.items():
        ruta = plantillas_dir / nombre
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(texto, encoding="utf-8", newline="\n")


def comprobar_o_generar(raiz: Path, generar: bool) -> None:
    datos = {nombre: cargar_jsonl(raiz / "datos" / f"{nombre}.jsonl")
             for nombre in ("fuentes", "evidencias", "fichas")}
    directorio = raiz / "plantillas"
    plantillas = {ruta.relative_to(directorio).as_posix(): ruta.read_text(encoding="utf-8")
                  for ruta in sorted(directorio.rglob("*.md"))}
    documentos = renderizar(datos, plantillas)
    diferencias = [nombre for nombre, texto in documentos.items()
                   if not (raiz / nombre).is_file() or (raiz / nombre).read_text(encoding="utf-8") != texto]
    if diferencias and not generar:
        raise ValueError("Vistas desactualizadas: " + ", ".join(diferencias))
    for nombre in diferencias:
        (raiz / nombre).write_text(documentos[nombre], encoding="utf-8", newline="\n")
    print(f"Fuentes={len(datos['fuentes'])}; evidencias={len(datos['evidencias'])}; "
          f"fichas={len(datos['fichas'])}; vistas={len(documentos)}; actualizadas={len(diferencias)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", choices=("inicializar", "generar", "verificar"))
    args = parser.parse_args()
    if args.accion == "inicializar":
        inicializar(ROOT)
    else:
        comprobar_o_generar(ROOT, args.accion == "generar")


if __name__ == "__main__":
    main()
