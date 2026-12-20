#!/usr/bin/env python3
"""Scanner estático de sinais de 'slop' em CSS/HTML/JSX/TSX (stdlib apenas).

Não julga gosto: aponta padrões que merecem uma segunda olhada, mapeados para
os IDs dos princípios do ai-unslop. Rode antes da revisão visual:

    python scripts/audit.py <arquivo-ou-pasta> [...]
    python scripts/audit.py <alvo> --json     # saída para automação
"""
import argparse
import json
import re
import sys
from pathlib import Path

EXTS = {".css", ".scss", ".html", ".htm", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"}

# (id_principio, severidade, regex, mensagem)
RULES = [
    ("11", "warn", re.compile(r"(linear|radial|conic)-gradient\([^)]*(violet|purple|indigo|#7[0-9a-f]{5}|#6[0-9a-f]{5})", re.I),
     "Gradiente roxo/azul: cor é identidade ou template? (preserve se for da marca)"),
    ("13", "warn", re.compile(r"backdrop-filter\s*:[^;}]*blur\(", re.I),
     "Glassmorphism (backdrop blur): comunica estado/identidade ou só decora?"),
    ("13", "info", re.compile(r"box-shadow\s*:[^;}]*blur\((?:[3-9]\d|[1-9]\d{2,})", re.I),
     "Sombra com blur alto e repetida: elevação proposital ou template?"),
    ("12", "warn", re.compile(r"[\U0001F300-\U0001FAFF☀-➿]"),
     "Emoji presente: se for ícone de UI, troque por ícone consistente da família (12)"),
    ("05", "info", re.compile(r"font-family\s*:\s*['\"]?(Inter|Roboto|Poppins|Montserrat)['\"]?\s*(;|,)", re.I),
     "Fonte genérica como única definição: existe token/tipografia do produto? (05)"),
    ("14", "info", re.compile(r"border-radius\s*:\s*(999|50%)", re.I),
     "Radius pill/full: harmonia com o raio interno do contêiner? (14)"),
    ("08", "info", re.compile(r"letter-spacing\s*:\s*0\.[2-9]\d*em", re.I),
     "Tracking largo em labels: hierarquia proposital ou padrão copiado? (08)"),
    ("05", "warn", re.compile(r"!important", re.I),
     "!important: sinal de tokens competindo — resolva na fonte (05)"),
    ("17", "info", re.compile(r"style=\{\{", re.I),
     "Estilo inline em JSX: candidato a token/classe reutilizável (05/17)"),
]


def scan_file(path: Path):
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return [{"file": str(path), "line": 0, "principle": "-", "severity": "error", "message": str(e)}]
    findings = []
    lines = text.splitlines()
    for pid, sev, rx, msg in RULES:
        for i, line in enumerate(lines, 1):
            if rx.search(line):
                findings.append({"file": str(path), "line": i, "principle": pid,
                                 "severity": sev, "message": msg})
    return findings


def collect(paths):
    out = []
    for p in paths:
        p = Path(p)
        if p.is_dir():
            out += [f for f in sorted(p.rglob("*")) if f.suffix.lower() in EXTS]
        elif p.is_file():
            out.append(p)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Auditoria estática anti-slop (sinais, não vereditos).")
    ap.add_argument("targets", nargs="+", help="Arquivos ou pastas .css/.html/.jsx/.tsx...")
    ap.add_argument("--json", action="store_true", help="Sai em JSON")
    ap.add_argument("--strict", action="store_true", help="Exit 1 se houver qualquer achado")
    a = ap.parse_args(argv)

    findings = []
    for f in collect(a.targets):
        findings += scan_file(f)

    if a.json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} [{f['severity']}] (#{f['principle']}) {f['message']}")
        print(f"\n{len(findings)} sinal(is). Confira cada um contra a marca e o contexto "
              f"antes de mexer — sinal não é veredito (ver references/principles.md).")
    return 1 if (a.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
