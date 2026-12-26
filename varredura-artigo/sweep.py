"""Varredura do artigo inteiro com o verificador do feedback-review.

Roda o ``check.py`` uma vez sobre o documento todo (o que pega resumo,
destaques, resumo gráfico, perguntas da introdução e bibliografia) e uma vez
por seção, e escreve uma tabela de achados por regra e seção, com a lista
completa de cada seção logo abaixo. A tabela diz onde concentrar a passada de
leitura; cada linha continua sendo candidata, não defeito.

Uso:

    python3 .claude/skills/varredura-artigo/sweep.py <tex> --lang pt \
        [--bib <bib>] [--out analysis/revisao/<artigo>-varredura-<data>.md]
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

CHECK: Path = Path(__file__).resolve().parent.parent / "feedback-review" / "check.py"
"""Verificador do feedback-review, que esta varredura só orquestra."""

SECTION: re.Pattern[str] = re.compile(r"^\\section\{([^}]*)\}")
"""Título de seção numerada; ``\\section*`` (declarações) fica de fora."""


def section_names(tex: Path) -> list[str]:
    """Lista os títulos das seções numeradas, na ordem do documento.

    Args:
        tex (Path): Arquivo principal do artigo.

    Returns:
        list[str]: Títulos como aparecem no ``\\section{}``.
    """
    names: list[str] = []
    for line in tex.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("%"):
            continue
        match: re.Match[str] | None = SECTION.match(line.strip())
        if match:
            names.append(match.group(1))
    return names


def run_check(tex: Path, lang: str, bib: Path | None, section: str | None) -> str:
    """Roda o ``check.py`` e devolve a saída em texto.

    Args:
        tex (Path): Arquivo principal do artigo.
        lang (str): ``pt`` ou ``en``.
        bib (Path | None): Bibliografia, só na passada do documento inteiro.
        section (str | None): Título da seção, ou ``None`` para o documento todo.

    Returns:
        str: O relatório em markdown impresso pelo verificador.
    """
    command: list[str] = [sys.executable, str(CHECK), str(tex), "--lang", lang]
    if bib is not None:
        command += ["--bib", str(bib)]
    if section is not None:
        command += ["--section", section]
    return subprocess.run(command, capture_output=True, text=True, check=False).stdout


def count_rules(report: str) -> dict[str, int]:
    """Conta os achados por regra a partir dos cabeçalhos ``## X00 (n)``.

    Args:
        report (str): Saída do verificador.

    Returns:
        dict[str, int]: Número de achados por código de regra.
    """
    return {code: int(n) for code, n in re.findall(r"^## ([A-G]\d{2}) \((\d+)\)", report, re.M)}


def main() -> None:
    """Lê os argumentos, roda as passadas e escreve a tabela consolidada."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tex", type=Path)
    parser.add_argument("--lang", choices=["pt", "en"], default="pt")
    parser.add_argument("--bib", type=Path, default=None)
    parser.add_argument("--out", type=Path, default=None)
    args: argparse.Namespace = parser.parse_args()

    whole: str = run_check(args.tex, args.lang, args.bib, None)
    sections: list[str] = section_names(args.tex)
    per_section: dict[str, str] = {name: run_check(args.tex, args.lang, None, name) for name in sections}

    counts: dict[str, dict[str, int]] = {name: count_rules(text) for name, text in per_section.items()}
    rules: list[str] = sorted({code for table in counts.values() for code in table} | set(count_rules(whole)))
    totals: dict[str, int] = defaultdict(int)
    lines: list[str] = [f"# Varredura: {args.tex}", "", "| Seção | " + " | ".join(rules) + " |"]
    lines.append("|---|" + "---|" * len(rules))
    for name in sections:
        row: list[str] = [str(counts[name].get(code, "")) for code in rules]
        for code in rules:
            totals[code] += counts[name].get(code, 0)
        lines.append(f"| {name} | " + " | ".join(row) + " |")
    whole_counts: dict[str, int] = count_rules(whole)
    lines.append("| Documento inteiro | " + " | ".join(str(whole_counts.get(code, "")) for code in rules) + " |")
    lines += ["", "Só no documento inteiro: resumo, destaques, resumo gráfico (D07), perguntas (A13) e bibliografia (F02).", ""]
    lines += ["## Documento inteiro", "", whole.strip(), ""]
    for name in sections:
        lines += [f"## Seção: {name}", "", per_section[name].strip(), ""]
    output: str = "\n".join(lines)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
        print(args.out)
    print("\n".join(lines[: 6 + len(sections)]))


if __name__ == "__main__":
    main()
