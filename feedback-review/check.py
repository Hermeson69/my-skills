"""Verificador automático das regras do feedback-review.

Lê um `.tex`, aplica as regras do `regras.md` que podem ser detectadas por
padrão e imprime os achados agrupados por código de regra, com a linha do
fonte. Achado automático é candidato: a decisão de corrigir é de quem lê.

Uso:
    python3 .claude/skills/feedback-review/check.py work-periodic/main.tex \
        --lang pt --bib work-periodic/cas-refs.bib --section "Resultados"
"""

import argparse
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path


PT_FIRST_PERSON: str = (
    r"\b(medimos|relatamos|declaramos|usamos|utilizamos|mostramos|propomos|"
    r"observamos|avaliamos|apresentamos|treinamos|comparamos|nosso|nossa|"
    r"nossos|nossas)\b"
)
EN_FIRST_PERSON: str = r"\b(we|our|ours|us)\b"
PT_METADISCOURSE: str = (
    r"(\b(Primeir[oa]|Segund[oa]|Terceir[oa]|Quart[oa])\s*[:,]|\bpor fim\b|"
    r"\b(esta|nesta|a próxima|a seguir,? a) seção (discute|apresenta|descreve)\b|"
    r"\bfecham a lista\b)"
)
EN_METADISCOURSE: str = (
    r"(\b(First|Second|Third|Finally)\s*,|\bthis section (discusses|presents|describes)\b)"
)
PT_READER: str = r"\b(para quem (pretend|vai|quer)|o leitor|caro leitor)\w*"
EN_READER: str = r"\b(the reader|you)\b"
PT_UNIVERSAL: str = (
    r"\b(nenhum|nenhuma|todos os trabalhos|a literatura|sempre|nunca|"
    r"não vão além|param por aí|ignoram|falham em)\b"
)
EN_UNIVERSAL: str = r"\b(no prior work|all prior work|the literature|always|never|ignore)\b"
PT_CAUSAL: str = r"\b(atribui|atribuem|causa|causam|prova|provam|demonstra|demonstram|garante|garantem)\b"
EN_CAUSAL: str = r"\b(attributes?|causes?|proves?|demonstrates?|guarantees?)\b"
FACTOR: str = r"\b(fator|vezes|factor|times)\b[^.;:]{0,60}"
PT_VAGUE: list[str] = [
    r",\s*(a|da|na)\s+(escala|ordem de grandeza|ordem|magnitude)\s+d[aoe]s?\b",
    r"\b(do|o|com o|de)\s+mesmo\s+(tamanho|nível|valor|patamar)\b(?!\s+(d[aeo]\b|que\b))",
    r"(?<!\d)[;:,]\s*\d+(,\d+)?\s*\\?%\s+contra\s+\d",
    r"\b(os|as|dos|das|aos|nos|nas) (dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze)\b(?!\s+(\\textit\{)?([a-zà-ú\-]+s\b|(?-i:[A-Z])))",
]
EN_VAGUE: list[str] = [
    r",\s*(the|on the)\s+(scale|order of magnitude|order)\s+of\b",
    r"\bthe same (size|level|value)\b(?!\s+as)",
    r"(?<!\d)[;:,]\s*\d+(\.\d+)?\s*\\?%\s+(versus|against|vs\.?)\s+\d",
]
PT_JARGON: list[tuple[str, str]] = [
    ("validação cruzada", r"validação cruzada"),
    ("fold", r"\bfolds?\b"),
    ("semente", r"\bsementes?\b"),
    ("F1", r"\bF1\b"),
    ("acurácia balanceada", r"acurácia balanceada"),
    ("sensibilidade", r"\bsensibilidade\b"),
    ("especificidade", r"\bespecificidade\b"),
    ("AUC", r"\bAUC\b"),
    ("Brier", r"\bBrier\b"),
    ("calibração", r"\bcalibra(ção|da|do|r)\b"),
    ("temperatura", r"\btemperatura\b"),
    ("logit", r"\blogits?\b"),
    ("fusão tardia", r"fusão tardia"),
    ("fusão", r"\bfusão\b"),
    ("stacking", r"\bstacking\b"),
    ("sonda linear", r"sonda linear"),
    ("auto-supervisionada", r"auto-supervisionad"),
    ("embedding", r"\bembeddings?\b"),
    ("backbone", r"\bbackbones?\b"),
    ("checkpoint", r"\bcheckpoints?\b"),
    ("Grad-CAM", r"Grad-CAM"),
    ("mAP", r"\bmAP\b"),
    ("bootstrap", r"\bbootstrap\b"),
    ("Wilcoxon", r"\bWilcoxon\b"),
    ("Friedman", r"\bFriedman\b"),
    ("Bonferroni", r"\bBonferroni\b"),
    ("valor-p", r"valor-p"),
    ("intervalo de confiança", r"intervalo de confiança"),
    ("kappa", r"\\kappa|\bkappa\b"),
    ("Spearman", r"\bSpearman\b"),
    ("aprendizado confiante", r"aprendizado confiante"),
    ("ablação", r"\babla(ção|ções)\b"),
    ("aumento de dados", r"aumento de dados"),
    ("quantização", r"\bquantiza|\bINT8\b"),
    ("FLOPs", r"\bFLOPs\b"),
    ("segmentação", r"\bsegmenta(ção|ções|dor)\b"),
    ("corte", r"\bcorte padrão\b|\bcorte de 0"),
    ("pipeline", r"\bpipelines?\b"),
    ("k-NN", r"k\$?-NN"),
    ("SVM", r"\bSVM\b"),
    ("partição", r"\bpartiç(ão|ões)\b"),
    ("aprendizado profundo", r"aprendizado profundo"),
    ("Random Forest", r"Random Forest|\bRF\b"),
    ("Mann-Whitney", r"Mann-Whitney"),
    ("precisão", r"(?<!meia\s)\bprecisão\b(?!\s+(média|simples|numérica))"),
    ("acurácia", r"\bacurácia\b(?!\s+balanceada)"),
    ("perda logarítmica", r"perda logarítmica"),
    ("superconfiança", r"\bsuperconfian"),
    ("validação aninhada", r"\baninhad[ao]\b"),
    ("constância de cor", r"constância de cor"),
    ("curva de decisão", r"curva de decisão"),
    ("auto-augment", r"auto-augment"),
    ("meia precisão", r"meia precisão|\bFP16\b"),
    ("representação congelada", r"representação congelada|\bcongelad[ao]\b"),
    ("espaço de cor", r"espaço de cor|\bYCrCb\b|\bLab\b"),
]
EN_JARGON: list[tuple[str, str]] = [
    ("cross-validation", r"cross-validation"),
    ("fold", r"\bfolds?\b"),
    ("seed", r"\bseeds?\b"),
    ("F1", r"\bF1\b"),
    ("sensitivity", r"\bsensitivity\b"),
    ("specificity", r"\bspecificity\b"),
    ("AUC", r"\bAUC\b"),
    ("calibration", r"\bcalibrat"),
    ("stacking", r"\bstacking\b"),
    ("embedding", r"\bembeddings?\b"),
    ("backbone", r"\bbackbones?\b"),
    ("checkpoint", r"\bcheckpoints?\b"),
    ("mAP", r"\bmAP\b"),
    ("bootstrap", r"\bbootstrap\b"),
    ("Wilcoxon", r"\bWilcoxon\b"),
    ("Bonferroni", r"\bBonferroni\b"),
    ("p-value", r"p-value"),
    ("confidence interval", r"confidence interval"),
    ("ablation", r"\bablation\b"),
    ("quantization", r"\bquantiz|\bINT8\b"),
    ("FLOPs", r"\bFLOPs\b"),
    ("thread", r"\bthreads?\b"),
    ("Random Forest", r"Random Forest|\bRF\b"),
    ("Mann-Whitney", r"Mann-Whitney"),
    ("precision", r"\bprecision\b(?!\s+(average|mode))"),
    ("log loss", r"log(arithmic)? loss"),
    ("overconfidence", r"\boverconfiden"),
    ("nested cross-validation", r"\bnested\b"),
    ("decision curve", r"decision curve"),
    ("auto-augment", r"auto-augment"),
    ("half precision", r"half precision|\bFP16\b"),
    ("frozen backbone", r"\bfrozen\b"),
    ("color space", r"colou?r space|\bYCrCb\b|\bLab\b"),
]
PT_EXPLAINED: str = (
    r"\(|\bou seja\b|\bisto é\b|\bque (mede|indica|dá|diz|conta|estima|divide|separa|vai|varia|representa|corresponde)\b|"
    r"^[^.;]{0,50}\b(mede|medem|estima|compara)\b|"
    r"[;:,]\s+(esse|este|cujo|cuja)\s+(canal|termo|valor|número|índice|teste|coeficiente)\b|"
    r"\bchamad[ao]s?\b|\b(é|são) (o|a|os|as|um|uma)\b|:\s|\bdefinid[ao]\b|"
    r"^[^.;]{0,40},\s+(que|o|a|os|as|um|uma|isto)\b|^[^.;,]{0,12},\s+(?!(e|ou|mas|nem)\s)[a-zà-ú]+\s+[a-zà-ú]+\s+(entre|de|do|da|que)\b"
)
EN_EXPLAINED: str = (
    r"\(|\bthat is\b|\bi\.e\.|\bwhich (measures|counts|estimates|is)\b|\bcalled\b|"
    r"\b(is|are) (the|a|an)\b|:\s|\bdefined\b|^[^.;]{0,40},\s+(which|that|the|a|an)\b"
)
FOREIGN_ITALIC: list[str] = [
    "fold",
    "folds",
    "pipeline",
    "backbone",
    "checkpoint",
    "checkpoints",
    "stacking",
    "features",
    "bootstrap",
    "jitter",
    "smartphone",
    "embedding",
]
ACRONYM_WHITELIST: set[str] = {
    "FAMACHA",
    "YOLO",
    "ONNX",
    "CUDA",
    "GLCM",
    "LBP",
    "NVML",
    "RAPL",
    "EXIF",
    "HSV",
    "HLS",
    "RGB",
    "LUV",
    "YCrCb",
    "PI",
    "IEEE",
    "ACM",
    "SGD",
    "AUC",
    "TPE",
    "INT8",
    "DINOv2",
    "ViT",
    "ROC",
    "CNPq",
    "MIDR",
    "UFPI",
    "CRediT",
    "MAE",
    "QWK",
    "NN",
    "GB",
    "MB",
    "ResNet",
    "VGG19",
    "AlexNet",
    "LeNet",
    "ZFNet",
    "ImageNet",
    "NVIDIA",
    "CAM",
    "SheepEye",
    "QP1",
    "QP2",
    "QP3",
    "QP4",
    "QP5",
    "RQ1",
    "RQ2",
    "RQ3",
    "RQ4",
    "RQ5",
}
SYMBOLS: list[tuple[str, str]] = [
    ("kappa", r"\\kappa"),
    ("rho", r"\\rho"),
    ("a*", r"a\^\{?\*\}?"),
    ("L*", r"L\^\{?\*\}?"),
    ("b*", r"b\^\{?\*\}?"),
    ("sigma", r"\\sigma"),
]
"""Símbolo matemático que o leitor de fora não decifra sem explicação."""
EQUALITY_PT: str = (
    r"\b(iguala[mr]?|empata[mr]?|empate|(?<!não são )(?<!não é )equivalentes?|indistinguíve\w*|inequívoc\w*|"
    r"(o|no) mesmo lugar|ausência de efeito)\b"
)
EQUALITY_EN: str = (
    r"\b(tied(?! to)|(?<!not )equivalent|indistinguishable|unequivocal\w*|"
    r"the same place|absence of (an )?effect)\b"
)
"""Afirmação de igualdade ou de ausência de efeito, que pede teste ou intervalo."""
TEST_CUE: str = (
    r"p\s*[=<>]|\bIC\b|intervalo|interval|\bCI\b|sem teste|without (a )?test|"
    r"de oito sementes|of eight seeds|\d+ de \d+ sementes|\bpontos?\b de diferença|"
    r"threshold|limiar de leitura|critério"
)
CONVENTION_PT: str = (
    r"\b(referência usual|prática (comum|usual|padrão)|amplamente usad\w*|é comum|"
    r"costuma-se|padrão da área|consagrad[ao] na literatura)\b"
)
CONVENTION_EN: str = (
    r"\b(standard practice|common practice|widely used|commonly used|usual reference|"
    r"de facto standard)\b"
)
"""Afirmação sobre o costume da área, que pede citação na própria frase."""
GRANDEZA: str = (
    r"\b(energia|latência|tempo|memória|FLOPs?|operações|parâmetros|custo|núcleos|"
    r"sorteios|vezes por|imagens|arquivo|disco|acelera|velocidade|"
    r"energ\w*|latenc\w*|time|memor\w*|param\w*|cost|cores?|file|speed|arithmetic|aritmética|"
    r"\dJ\b|\bms\b|\bGB\b|"
    r"especificidade|sensibilidade|F1|AUC|precisão|acurácia|temperatura)\b"
)
"""Nome de grandeza que, perto de um fator, diz de que ele é."""
BATCH_SIZE_PT: str = r"\blotes? (de \d+ (imagens|amostras)|de \d+\b(?! a )|unitário)|\d+ (imagens|amostras) por lote"
BATCH_SIZE_EN: str = r"\bbatch(es)? (of \d+|size)|\d+ (images|samples) per batch"
"""``lote`` no sentido de *batch* de treino, que colide com lote de aquisição."""
LITERATURE: str = r"(\\cite|literatura|trabalhos|estudos|autores|literature|prior work|studies)"
PT_HEDGE: str = r"\b(costuma|costumam|em geral|geralmente|na maior parte|raramente|tendem|tende)\b"
MARKERS: str = r"(\[FALTA\]|>> |\bTODO\b|\bXXX\b|\[FIGURA)"
UNITS: str = r"(^|[^A-Za-z0-9_])[0-9]+(ms|GB|MB|kB|J|W|s)\b"


@dataclass
class Finding:
    """Um achado de regra numa linha do fonte.

    Attributes:
        rule (str): Código da regra no `regras.md`.
        line (int): Linha do fonte, contada a partir de 1.
        text (str): Trecho que motivou o achado.
    """

    rule: str
    line: int
    text: str


@dataclass
class Report:
    """Achados acumulados de uma execução.

    Attributes:
        findings (dict[str, list[Finding]]): Achados agrupados por regra.
    """

    findings: dict[str, list[Finding]] = field(default_factory=lambda: defaultdict(list))

    def add(self, rule: str, line: int, text: str) -> None:
        """Registra um achado.

        Args:
            rule (str): Código da regra.
            line (int): Linha do fonte.
            text (str): Trecho que motivou o achado.
        """
        self.findings[rule].append(Finding(rule, line, text.strip()[:140]))


def strip_comment(line: str) -> str:
    """Remove o comentário LaTeX de uma linha, preservando `\\%`.

    Args:
        line (str): Linha do fonte.

    Returns:
        str: A linha sem o trecho comentado.
    """
    return re.sub(r"(?<!\\)%.*$", "", line)


def mask_environments(lines: list[str], names: tuple[str, ...]) -> list[str]:
    """Esvazia as linhas que estão dentro dos ambientes indicados.

    Coordenada de TikZ, especificação de tabela e código geram falso positivo
    em quase toda regra de prosa, então o conteúdo desses ambientes vira
    linha vazia, preservando a numeração.

    Args:
        lines (list[str]): Linhas do fonte, já sem comentário.
        names (tuple[str, ...]): Nomes dos ambientes a esvaziar.

    Returns:
        list[str]: Linhas com os ambientes esvaziados.
    """
    out: list[str] = []
    depth: int = 0
    pattern: str = "|".join(re.escape(name) for name in names)
    for line in lines:
        opens: int = len(re.findall(r"\\begin\{(%s)\}" % pattern, line))
        closes: int = len(re.findall(r"\\end\{(%s)\}" % pattern, line))
        out.append("" if depth or opens else line)
        depth = max(0, depth + opens - closes)
    return out


def mask_definitions(lines: list[str]) -> list[str]:
    """Esvazia definições de comando cujo corpo é código de desenho.

    Uma macro que desenha com TikZ, como a barra de lotes da Figura de
    metodologia, carrega coordenada e fator de escala fora do ambiente
    `tikzpicture`, então escapa do mascaramento de ambiente e vira decimal com
    ponto (B01) e unidade sem espaço (B02) falsos. Definição de comando nunca é
    prosa, e o corpo só é esvaziado quando contém primitiva de desenho, para
    não esconder textura de prosa guardada em macro.

    Args:
        lines (list[str]): Linhas do fonte, já sem comentário.

    Returns:
        list[str]: Linhas com essas definições esvaziadas, preservando a
        numeração.
    """
    out: list[str] = list(lines)
    index: int = 0
    while index < len(out):
        if not re.match(r"\s*\\(newcommand|renewcommand|providecommand|def)\b", out[index]):
            index += 1
            continue
        depth: int = out[index].count("{") - out[index].count("}")
        end: int = index
        while depth > 0 and end + 1 < len(out):
            end += 1
            depth += out[end].count("{") - out[end].count("}")
        block: str = "\n".join(out[index : end + 1])
        if re.search(r"\\(fill|draw|node|path|shade|pgf[a-z]*)\b|rectangle", block):
            for position in range(index, end + 1):
                out[position] = ""
        index = end + 1
    return out


def section_range(lines: list[str], name: str) -> tuple[int, int]:
    """Acha o intervalo de linhas de uma seção pelo título.

    Args:
        lines (list[str]): Linhas do fonte.
        name (str): Trecho do título da seção (`\\section{...}`).

    Returns:
        tuple[int, int]: Índices de início (inclusivo) e fim (exclusivo).

    Raises:
        SystemExit: Se nenhuma seção com esse título for encontrada.
    """
    start: int | None = None
    for index, line in enumerate(lines):
        match: re.Match[str] | None = re.search(r"\\section\*?\{([^}]*)\}", line)
        if match and start is None and name.lower() in match.group(1).lower():
            start = index
        elif match and start is not None:
            return start, index
    if start is None:
        raise SystemExit(f"seção não encontrada: {name}")
    return start, len(lines)


def prose_text(line: str) -> str:
    """Reduz uma linha a prosa, sem macro, matemática nem argumento técnico.

    Args:
        line (str): Linha do fonte.

    Returns:
        str: Texto aproximado da linha como aparece no PDF.
    """
    line = line.replace("{,}", ",").replace("\\,", "")
    line = re.sub(r"\\(ref|label|cite|eqref|url|href|texttt|includegraphics)\{[^}]*\}", " ", line)
    line = re.sub(r"\$[^$]*\$", " 0 ", line)
    line = re.sub(r"\\(textit|textbf|emph|paragraph|textsc)\{([^{}]*)\}", r"\2", line)
    line = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", line)
    return re.sub(r"[{}~]", " ", line)


def paragraphs(lines: list[str], offset: int) -> list[tuple[int, str]]:
    """Agrupa linhas de prosa em parágrafos separados por linha em branco.

    Args:
        lines (list[str]): Linhas já sem comentário e sem floats.
        offset (int): Índice da primeira linha no arquivo inteiro.

    Returns:
        list[tuple[int, str]]: Linha inicial (base 1) e texto de cada parágrafo.
    """
    out: list[tuple[int, str]] = []
    buffer: list[str] = []
    first: int = 0
    for index, line in enumerate(lines):
        is_break: bool = not line.strip() or bool(
            re.match(r"\s*\\(section|subsection|subsubsection|paragraph|begin|end|maketitle|item)\b", line)
        )
        if is_break:
            if buffer:
                out.append((first, " ".join(buffer)))
            buffer = []
            continue
        if not buffer:
            first = offset + index + 1
        buffer.append(prose_text(line))
    if buffer:
        out.append((first, " ".join(buffer)))
    return out


def check_lines(lines: list[str], offset: int, lang: str, report: Report) -> None:
    """Aplica as regras que olham uma linha de cada vez.

    Args:
        lines (list[str]): Linhas de prosa, sem comentário e sem floats técnicos.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        report (Report): Acumulador de achados.
    """
    pt: bool = lang == "pt"
    patterns: list[tuple[str, str, int]] = [
        ("C02", PT_FIRST_PERSON if pt else EN_FIRST_PERSON, re.I),
        ("C03", PT_METADISCOURSE if pt else EN_METADISCOURSE, 0),
        ("C04", PT_READER if pt else EN_READER, re.I),
        ("A04", PT_UNIVERSAL if pt else EN_UNIVERSAL, re.I),
        ("A03", PT_CAUSAL if pt else EN_CAUSAL, re.I),
        ("B04", FACTOR, re.I),
        ("G01", MARKERS, 0),
    ]
    for index, raw in enumerate(lines):
        number: int = offset + index + 1
        if not raw.strip():
            continue
        if re.search(r"(?<![-!<])(---|--)(?![-]|>)|[—–]", raw) and "\\url" not in raw:
            report.add("C01", number, raw)
        if re.search(r"(?<!\\)%", raw):
            report.add("B03", number, raw)
        bare: str = re.sub(r"\\(texttt|url|href|cite|ref|label)\{[^}]*\}", "", raw)
        if re.search(UNITS, bare):
            report.add("B02", number, raw)
        if pt and not re.search(r"\\(setlength|renewcommand|begin\{tabular)", bare):
            for match in re.finditer(r"[0-9]\.([0-9]+)", re.sub(r"\$[^$]*\$", "", bare)):
                if len(match.group(1)) != 3:
                    report.add("B01", number, raw)
                    break
        if pt and re.search(r"\bvs\.|\$\\sim\$", raw):
            report.add("C08", number, raw)
        text: str = prose_text(raw)
        for rule, pattern, flags in patterns:
            if rule == "A04" and not re.search(LITERATURE, raw, re.I):
                continue
            match: re.Match[str] | None = re.search(pattern, text, flags)
            if not match:
                continue
            if rule == "A04" and match.group(0).lower() == "a literatura":
                window: str = (
                    (prose_text(lines[index - 1])[-80:] if index else "")
                    + " "
                    + text
                    + " "
                    + (prose_text(lines[index + 1])[:80] if index + 1 < len(lines) else "")
                )
                if re.search(PT_HEDGE, window, re.I):
                    continue
            if rule == "B04":
                previous: str = prose_text(lines[index - 1]) if index else ""
                following: str = prose_text(lines[index + 1]) if index + 1 < len(lines) else ""
                window: str = previous[-80:] + " " + text[: match.end() + 60] + " " + following[:40]
                if re.search(GRANDEZA, window, re.I) or re.search(r"\b(fator (que|de escala)|as the factor|como fator|o fator)\b", text, re.I):
                    continue
            report.add(rule, number, raw)
        cleaned: str = re.sub(r"\\textit\{[^}]*\}", " ", re.sub(r"\\(ref|label|cite)\{[^}]*\}", " ", raw))
        for word in FOREIGN_ITALIC:
            if pt and re.search(r"(?<![\w{\\-])%s(?![\w}])" % word, cleaned):
                report.add("D03", number, raw)
                break


def check_repeats(lines: list[str], offset: int, report: Report) -> None:
    """Acha palavra repetida em sequência, inclusive entre linhas.

    Args:
        lines (list[str]): Linhas de prosa.
        offset (int): Índice da primeira linha no arquivo inteiro.
        report (Report): Acumulador de achados.
    """
    previous: str | None = None
    for index, raw in enumerate(lines):
        line: str = re.sub(r"\$[^$]*\$", " \x00 ", raw)
        line = re.sub(r"\\[a-zA-Z]+\*?", " ", line)
        line = re.sub(r"[&{}\\~()\[\]]", " \x00 ", line)
        for token in re.finditer(r"\x00|[\wÀ-ÿ.]+", line):
            current: str = token.group(0)
            if current == "\x00":
                previous = None
                continue
            if previous and previous.lower() == current.lower() and not current.replace(".", "").isdigit():
                report.add("C07", offset + index + 1, f"{previous} {current}")
            previous = current


def check_paragraphs(lines: list[str], offset: int, report: Report) -> None:
    """Mede parágrafos e frases contra as faixas do catálogo.

    Args:
        lines (list[str]): Linhas de prosa, sem floats.
        offset (int): Índice da primeira linha no arquivo inteiro.
        report (Report): Acumulador de achados.
    """
    for first, text in paragraphs(lines, offset):
        words: int = len(text.split())
        if words >= 20 and not 100 <= words <= 150:
            report.add("C05", first, f"{words} palavras: {text[:90]}")
        for sentence in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý])", text):
            if len(sentence.split()) > 45:
                report.add("C06", first, f"{len(sentence.split())} palavras: {sentence[:90]}")


def check_vague(lines: list[str], offset: int, lang: str, report: Report) -> None:
    """Acha comparação implícita: aposto que conclui, referente ausente, par sem sujeito.

    Roda sobre o parágrafo inteiro, porque a construção costuma atravessar a
    quebra de linha do fonte, e inclui o resumo, onde ela mais aparece.

    Args:
        lines (list[str]): Linhas de prosa, com o resumo e sem floats técnicos.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        report (Report): Acumulador de achados.
    """
    patterns: list[str] = PT_VAGUE if lang == "pt" else EN_VAGUE
    for first, text in paragraphs(lines, offset):
        for pattern in patterns:
            for match in re.finditer(pattern, text, re.I):
                window: str = text[max(0, match.start() - 70) : match.end() + 40]
                report.add("C09", first, f"...{window}...")


def check_jargon(lines: list[str], offset: int, lang: str, start: int, end: int, report: Report) -> None:
    """Acha termo técnico cuja primeira ocorrência não vem explicada.

    Percorre o glossário a partir do resumo, porque o resumo gráfico e os
    destaques são lidos à parte, e olha a frase da primeira ocorrência de
    cada termo atrás de um sinal de explicação (parêntese, "isto é", "que
    mede", aposto definidor). Tabela conta como ocorrência. A heurística é
    generosa com o sinal, então o que ela acusa é quase sempre termo usado
    sem explicação; o inverso não vale, e a leitura continua obrigatória.

    Args:
        lines (list[str]): Linhas de prosa a partir do resumo, sem ambiente técnico.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        start (int): Primeira linha (base 0) do trecho pedido.
        end (int): Linha (base 0, exclusiva) que fecha o trecho pedido.
        report (Report): Acumulador de achados.
    """
    glossary: list[tuple[str, str]] = PT_JARGON if lang == "pt" else EN_JARGON
    explained: str = PT_EXPLAINED if lang == "pt" else EN_EXPLAINED
    texts: list[str] = [prose_text(line) for line in lines]
    joined: str = "\n".join(texts)
    starts: list[int] = []
    position: int = 0
    for text in texts:
        starts.append(position)
        position += len(text) + 1
    for name, pattern in glossary:
        flexible: str = pattern.replace(" ", r"\s+")
        sensitive: tuple[str, ...] = ("F1", "AUC", "mAP", "FLOPs", "Random Forest", "espaço de cor", "color space")
        match: re.Match[str] | None = re.search(flexible, joined, 0 if name in sensitive else re.I)
        if not match:
            continue
        line_index: int = max(i for i, value in enumerate(starts) if value <= match.start())
        number: int = offset + line_index + 1
        if not start < number <= end:
            continue
        sentence_start: int = max(joined.rfind(". ", 0, match.start()), joined.rfind("\n\n", 0, match.start()), 0)
        sentence_end: int = joined.find(". ", match.end())
        sentence: str = joined[sentence_start : sentence_end if sentence_end > 0 else match.end() + 200]
        after: str = joined[match.start() : match.end() + 120]
        defined_before: bool = "(" in joined[max(0, match.start() - 4) : match.start()]
        if not defined_before and not re.search(explained, after):
            snippet: str = " ".join(sentence.split())[:150]
            report.add("D06", number, f"{name}: {snippet}")


def find_section(lines: list[str], names: tuple[str, ...]) -> tuple[int, int] | None:
    """Acha o intervalo de uma seção cujo título contém um dos nomes dados.

    Args:
        lines (list[str]): Linhas do fonte, sem comentário.
        names (tuple[str, ...]): Trechos de título aceitos, sem distinguir caixa.

    Returns:
        tuple[int, int] | None: Início (inclusivo) e fim (exclusivo), ou None
            se nenhuma seção tiver um desses títulos.
    """
    for name in names:
        try:
            return section_range(lines, name)
        except SystemExit:
            continue
    return None


def check_questions(lines: list[str], report: Report) -> None:
    """Confere se a introdução declara perguntas e se a conclusão as responde.

    A introdução precisa ter ao menos uma pergunta explícita (frase com "?")
    ou rotulada (QP1, RQ1). Cada rótulo declarado na introdução precisa
    reaparecer na conclusão, onde a pergunta é respondida.

    Args:
        lines (list[str]): Linhas do fonte, sem comentário.
        report (Report): Acumulador de achados.
    """
    intro: tuple[int, int] | None = find_section(lines, ("Introdução", "Introduction"))
    if intro is None:
        return
    text: str = "\n".join(prose_text(line) for line in lines[intro[0] : intro[1]])
    labels: list[str] = sorted(set(re.findall(r"\b(QP\d+|RQ\d+)\b", text)))
    if "?" not in text and not labels:
        report.add("A13", intro[0] + 1, "introdução sem pergunta motivadora explícita (nenhuma frase com '?' nem rótulo QP/RQ)")
        return
    conclusion: tuple[int, int] | None = find_section(lines, ("Conclus",))
    if conclusion is None:
        return
    closing: str = "\n".join(lines[conclusion[0] : conclusion[1]])
    for label in labels:
        if not re.search(r"\b%s\b" % label, closing):
            report.add("A13", conclusion[0] + 1, f"{label} declarada na introdução e sem resposta rotulada na conclusão")


HEADING: re.Pattern[str] = re.compile(r"\\(section|subsection|subsubsection|paragraph)\*?\{")
"""Comando de abertura de seção, subseção ou bloco ``\\paragraph``."""

DRY_OPENING: re.Pattern[str] = re.compile(
    r"^\s*(?:(?:A|O|As|Os|The|This)\s+)?(Tabela|Tabelas|Figura|Figuras|Table|Tables|Figure|Figures|Fig\.)\s*~?\\ref"
)
"""Primeira frase que começa remetendo a tabela ou figura ("A Tabela~\\ref{x} reúne...")."""


def heading_rest(line: str) -> str:
    """Devolve o texto que vem depois do título na mesma linha.

    Pula o argumento do comando de seção com as chaves balanceadas e os
    ``\\label`` colados a ele, para que ``\\paragraph{Título} Texto`` entregue
    ``Texto``.

    Args:
        line (str): Linha que contém o comando de seção.

    Returns:
        str: O texto depois do título e dos rótulos, possivelmente vazio.
    """
    match: re.Match[str] | None = HEADING.search(line)
    if match is None:
        return line
    depth: int = 1
    index: int = match.end()
    while index < len(line) and depth:
        depth += 1 if line[index] == "{" else -1 if line[index] == "}" else 0
        index += 1
    return re.sub(r"^(\s*\\label\{[^}]*\})*", "", line[index:])


def check_openings(lines: list[str], offset: int, report: Report) -> None:
    """Acusa seção que abre com remissão seca a tabela ou figura (C03).

    A primeira frase de seção, subseção ou ``\\paragraph`` deve dizer o
    conteúdo, com a remissão entre parênteses ou no fim, e não começar por "A
    Tabela~\\ref{x} resume...". Floats entre o título e o texto já chegam
    mascarados, e ``\\label`` e linha vazia são pulados.

    Args:
        lines (list[str]): Linhas sem comentário e sem floats.
        offset (int): Índice da primeira linha no arquivo inteiro.
        report (Report): Acumulador de achados.
    """
    pending: int | None = None
    for index, line in enumerate(lines):
        text: str = line
        if HEADING.search(line):
            pending = index
            text = heading_rest(line)
        if pending is None:
            continue
        stripped: str = text.strip()
        if not stripped or re.fullmatch(r"(\\label\{[^}]*\}\s*)+", stripped):
            continue
        if DRY_OPENING.search(stripped):
            report.add("C03", offset + index + 1, "seção abre com remissão a tabela ou figura: " + stripped[:70])
        pending = None


def sentences(lines: list[str], offset: int) -> list[tuple[int, str, str]]:
    """Divide os parágrafos em frases, guardando o fonte cru de cada uma.

    Args:
        lines (list[str]): Linhas sem comentário e sem floats.
        offset (int): Índice da primeira linha no arquivo inteiro.

    Returns:
        list[tuple[int, str, str]]: Linha inicial do parágrafo, frase em prosa e
        frase no fonte, com citação e matemática preservadas.
    """
    out: list[tuple[int, str, str]] = []
    for first, _ in paragraphs(lines, offset):
        index: int = first - offset - 1
        raw: list[str] = []
        while index < len(lines) and lines[index].strip():
            raw.append(lines[index].strip())
            index += 1
        joined: str = " ".join(raw)
        for piece in re.split(r"(?<=[.?!])\s+(?=[A-ZÀ-Ú(\\])", joined):
            out.append((first, prose_text(piece), piece))
    return out


def check_claims(lines: list[str], offset: int, lang: str, report: Report) -> None:
    """Acha igualdade sem teste (A15) e costume da área sem citação (A04).

    "Iguala", "empata", "o mesmo lugar", "ausência de efeito" e "inequívoca"
    afirmam algo que só um teste ou um intervalo sustenta; a frase precisa
    trazer o valor-p, o intervalo, a contagem de sementes ou dizer que não
    houve teste. "Referência usual" e "prática comum" afirmam o costume da
    área e pedem citação na própria frase.

    Args:
        lines (list[str]): Linhas de prosa, sem comentário e sem floats.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        report (Report): Acumulador de achados.
    """
    equality: str = EQUALITY_PT if lang == "pt" else EQUALITY_EN
    convention: str = CONVENTION_PT if lang == "pt" else CONVENTION_EN
    for first, text, raw in sentences(lines, offset):
        match: re.Match[str] | None = re.search(equality, text, re.I)
        if match and not re.search(TEST_CUE, raw, re.I):
            report.add("A15", first, " ".join(text.split())[:150])
        if re.search(convention, text, re.I) and "\\cite" not in raw:
            report.add("A04", first, "costume da área sem citação: " + " ".join(text.split())[:130])


def check_symbols(lines: list[str], offset: int, lang: str, start: int, end: int, report: Report) -> None:
    """Acha símbolo matemático cuja primeira ocorrência não vem explicada (D06).

    Olha o fonte cru a partir do resumo, inclusive figuras em TikZ, resumo
    gráfico e destaques, porque o leitor encontra o símbolo onde ele aparece
    primeiro, e não onde o texto o define. Dentro de figura ou de peça lida
    isolada não há como explicar, então a primeira ocorrência ali é sempre
    achado.

    Args:
        lines (list[str]): Linhas sem comentário, a partir do resumo.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        start (int): Primeira linha (base 0) do trecho pedido.
        end (int): Linha (base 0, exclusiva) que fecha o trecho pedido.
        report (Report): Acumulador de achados.
    """
    explained: str = PT_EXPLAINED if lang == "pt" else EN_EXPLAINED
    for name, pattern in SYMBOLS:
        isolated_block: bool = False
        for index, line in enumerate(lines):
            if re.search(r"\\begin\{(highlights|graphicalabstract)\}", line):
                isolated_block = True
            if re.search(r"\\end\{(highlights|graphicalabstract)\}", line):
                isolated_block = False
                continue
            match: re.Match[str] | None = re.search(pattern, line)
            if not match or isolated_block or "\\node" in line:
                continue
            number: int = offset + index + 1
            if not start < number <= end:
                break
            context: str = " ".join(lines[index : index + 3])
            rest: str = context[match.end() :]
            if context[: match.start()].count("$") % 2:
                rest = rest.split("$", 1)[-1]
            after: str = prose_text(rest)[:200]
            if not re.search(explained, after):
                report.add("D06", number, f"símbolo {name} sem explicação na primeira ocorrência: {line.strip()[:110]}")
            break


def check_isolated(lines: list[str], offset: int, report: Report) -> None:
    """Acha símbolo matemático em peça lida isolada (D07).

    Destaques e resumo gráfico são lidos fora do artigo, sem o texto que
    definiria um símbolo; nessas peças vale o nome por extenso.

    Args:
        lines (list[str]): Linhas do fonte, sem comentário.
        offset (int): Índice da primeira linha no arquivo inteiro.
        report (Report): Acumulador de achados.
    """
    inside: bool = False
    for index, line in enumerate(lines):
        if re.search(r"\\begin\{(highlights|graphicalabstract)\}", line):
            inside = True
        if inside:
            for name, pattern in SYMBOLS:
                if re.search(pattern, line):
                    report.add("D07", offset + index + 1, f"símbolo {name} em peça lida isolada: {line.strip()[:110]}")
        if re.search(r"\\end\{(highlights|graphicalabstract)\}", line):
            inside = False


def check_batch_sense(lines: list[str], offset: int, lang: str, report: Report) -> None:
    """Acha ``lote`` no sentido de *batch* num artigo que usa lote de aquisição (D02).

    Args:
        lines (list[str]): Linhas do fonte, sem comentário.
        offset (int): Índice da primeira linha no arquivo inteiro.
        lang (str): `pt` ou `en`.
        report (Report): Acumulador de achados.
    """
    text: str = "\n".join(lines)
    acquisition: str = r"lote de aquisição|\bLOBO\b" if lang == "pt" else r"acquisition batch|\bLOBO\b"
    if not re.search(acquisition, text, re.I):
        return
    pattern: str = BATCH_SIZE_PT if lang == "pt" else BATCH_SIZE_EN
    for index, line in enumerate(lines):
        if re.search(pattern, prose_text(line), re.I):
            report.add("D02", offset + index + 1, "lote no sentido de batch: " + line.strip()[:110])


def check_floats(source: str, start: int, end: int, report: Report) -> None:
    """Confere legenda, célula vazia e citação de cada tabela e figura.

    A citação por `\\ref` é procurada no fonte inteiro, porque um float da
    seção pode ser citado em outra.

    Args:
        source (str): Fonte inteiro, já sem comentário.
        start (int): Primeira linha (base 0) do trecho verificado.
        end (int): Linha (base 0, exclusiva) que fecha o trecho.
        report (Report): Acumulador de achados.
    """
    for match in re.finditer(r"\\begin\{(table|figure)\*?\}(.*?)\\end\{\1\*?\}", source, re.S):
        block: str = match.group(2)
        line: int = source[: match.start()].count("\n") + 1
        if not start < line <= end:
            continue
        label: re.Match[str] | None = re.search(r"\\label\{([^}]+)\}", block)
        name: str = label.group(1) if label else "sem rótulo"
        caption: re.Match[str] | None = re.search(r"\\caption\{", block)
        if caption:
            start: int = caption.end()
            depth: int = 1
            end: int = start
            while depth and end < len(block):
                depth += 1 if block[end] == "{" else -1 if block[end] == "}" else 0
                end += 1
            words: int = len(prose_text(block[start : end - 1]).split())
            if words > 50:
                report.add("E01", line, f"{name}: legenda com {words} palavras")
        if match.group(1) == "table":
            for row in re.findall(r"^[^\n]*\\\\", block, re.M):
                cells: list[str] = [cell.strip() for cell in row.rstrip("\\").split("&")]
                if len(cells) > 2 and any(not cell for cell in cells[1:]) and "multicolumn" not in row:
                    report.add("E02", line, f"{name}: {row.strip()[:100]}")
        if label and not re.search(r"\\ref\{%s\}" % re.escape(label.group(1)), source):
            report.add("E04", line, f"{name} nunca citado por \\ref")


def check_acronyms(lines: list[str], offset: int, report: Report) -> None:
    """Acha sigla usada antes da linha que a expande.

    A expansão é reconhecida pelo padrão `(SIGLA` ou `(SIGLA,`. Sigla sem
    expansão em lugar nenhum também é relatada, salvo os nomes consagrados
    da lista branca.

    Args:
        lines (list[str]): Linhas do corpo, sem comentário.
        offset (int): Índice da primeira linha do corpo no arquivo inteiro.
        report (Report): Acumulador de achados.
    """
    first_use: dict[str, int] = {}
    expansion: dict[str, int] = {}
    for index, raw in enumerate(lines):
        text: str = re.sub(r"\\(ref|label|cite|url|href|texttt|includegraphics)\{[^}]*\}", " ", raw)
        for match in re.finditer(r"\b([A-Z][A-Za-z]*[A-Z][A-Za-z0-9]*)\b", text):
            token: str = match.group(1)
            if token in ACRONYM_WHITELIST or token.startswith("YOLO") or len(token) > 8:
                continue
            first_use.setdefault(token, offset + index + 1)
            if re.search(r"\(%s[,)]|\b%s,? (é|são|is|are) (o|a|os|as|the)\b" % (re.escape(token), re.escape(token)), text):
                expansion.setdefault(token, offset + index + 1)
    for token, line in sorted(first_use.items(), key=lambda item: item[1]):
        if token in expansion and expansion[token] > line:
            report.add("D01", line, f"{token} usada na linha {line}, expandida na {expansion[token]}")
        elif token not in expansion:
            report.add("D01", line, f"{token} sem expansão encontrada (confirmar se é nome consagrado)")


def check_bib(source: str, bib: Path, report: Report) -> None:
    """Cruza chaves citadas no fonte com as definidas no `.bib`.

    Args:
        source (str): Fonte inteiro, sem comentário.
        bib (Path): Arquivo `.bib` do artigo.
        report (Report): Acumulador de achados.
    """
    defined: set[str] = set(
        re.findall(r"^@[a-zA-Z]+\{([^,\s]+)", bib.read_text(encoding="utf-8"), re.M)
    )
    cited: set[str] = {
        key.strip()
        for group in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]+)\}", source)
        for key in group.split(",")
    }
    for key in sorted(cited - defined):
        report.add("F02", 0, f"citada sem entrada: {key}")
    for key in sorted(defined - cited):
        report.add("F02", 0, f"entrada nunca citada: {key}")


def print_report(report: Report, path: Path) -> int:
    """Imprime os achados agrupados por regra.

    Args:
        report (Report): Achados acumulados.
        path (Path): Arquivo verificado.

    Returns:
        int: Total de achados.
    """
    total: int = sum(len(items) for items in report.findings.values())
    print(f"# feedback-review: {path} ({total} achados)\n")
    for rule in sorted(report.findings):
        items: list[Finding] = report.findings[rule]
        if not items:
            continue
        print(f"## {rule} ({len(items)})")
        for finding in items:
            where: str = f"l.{finding.line}" if finding.line else "bib"
            print(f"- {where}: {finding.text}")
        print()
    return total


def main() -> None:
    """Lê os argumentos, roda as verificações e imprime o relatório."""
    parser = argparse.ArgumentParser(description="Verificador do feedback-review.")
    parser.add_argument("tex", type=Path)
    parser.add_argument("--lang", choices=["pt", "en"], default="pt")
    parser.add_argument("--bib", type=Path, default=None)
    parser.add_argument("--section", default=None)
    args = parser.parse_args()

    raw_lines: list[str] = args.tex.read_text(encoding="utf-8").splitlines()
    lines: list[str] = mask_definitions([strip_comment(line) for line in raw_lines])
    body_start: int = next(
        (i for i, line in enumerate(lines) if "\\end{frontmatter}" in line or "\\maketitle" in line),
        next((i for i, line in enumerate(lines) if "\\begin{document}" in line), 0),
    )
    start, end = section_range(lines, args.section) if args.section else (body_start, len(lines))
    technical: tuple[str, ...] = ("tikzpicture", "tabular", "tabularx", "equation", "align", "lstlisting", "verbatim")
    prose: list[str] = mask_environments(lines, technical)
    no_floats: list[str] = mask_environments(prose, ("table", "table*", "figure", "figure*", "abstract", "keyword", "highlights"))

    report: Report = Report()
    check_lines(prose[start:end], start, args.lang, report)
    check_repeats(prose[start:end], start, report)
    check_paragraphs(no_floats[start:end], start, report)
    check_openings(no_floats[start:end], start, report)
    check_claims(no_floats[start:end], start, args.lang, report)
    check_batch_sense(lines[start:end], start, args.lang, report)
    with_abstract: list[str] = mask_environments(prose, ("table", "table*", "figure", "figure*"))
    document_start: int = next((i for i, line in enumerate(lines) if "\\begin{document}" in line), 0)
    vague_start: int = start if args.section else document_start
    check_vague(with_abstract[vague_start:end], vague_start, args.lang, report)
    abstract_start: int = next((i for i, line in enumerate(lines) if "\\begin{abstract}" in line), body_start)
    check_jargon(prose[abstract_start:], abstract_start, args.lang, start, end, report)
    symbols_start: int = document_start if not args.section else abstract_start
    check_symbols(lines[symbols_start:], symbols_start, args.lang, start, end, report)
    if not args.section:
        check_isolated(lines, 0, report)
    check_floats("\n".join(lines), start, end, report)
    if not args.section:
        check_questions(lines, report)
    check_acronyms(lines[body_start:], body_start, report)
    if args.section:
        report.findings["D01"] = [f for f in report.findings.get("D01", []) if start < f.line <= end]
    if args.bib:
        check_bib("\n".join(lines), args.bib, report)
    print_report(report, args.tex)


if __name__ == "__main__":
    main()
