#!/usr/bin/env python3
"""Kthen një skedar LaTeX në Word (.docx) pa humbur numërimin dhe formulat.

Përdorimi:  python3 tex2docx.py skedari.tex [rezultati.docx]

Më parë kompiloje skedarin dy herë me pdflatex: numrat merren nga skedari .aux.
Duhet pandoc. Për figurat PDF duhet edhe pdftoppm, për vizatimet TikZ edhe pdflatex.
Në fund shtypet çfarë mbeti për t'u parë me sy.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from html import unescape

FORMULA = "equation|align|alignat|flalign|gather|multline|eqnarray"
NIVELET = ["[1.]", "[(a)]", "[i.]", "[A.]"]  # numërimi i zakonshëm i enumerate, sipas thellësisë


def lexo(p):
    b = open(p, "rb").read()
    try:
        return b.decode("utf-8-sig")
    except UnicodeDecodeError:
        return b.decode("cp1252", "replace")


def bashko(p, dosja):
    r"""Burimi pa komente, me skedarët e \input dhe \include brenda."""
    t = re.sub(r"(?<!\\)((?:\\\\)*)%.*", r"\1", lexo(p))
    t = re.sub(r"(?s)\\begin\{comment\}.*?\\end\{comment\}", "", t)

    def fut(m):
        for q in (m[1].strip(), m[1].strip() + ".tex"):
            if os.path.isfile(os.path.join(dosja, q)):
                return "\n" + bashko(os.path.join(dosja, q), dosja) + "\n"
        return m[0]
    return re.sub(r"\\(?:input|include)\{([^}]*)\}", fut, t)


def lexo_aux(p):
    t = lexo(p) if os.path.isfile(p) else ""
    return t + "".join(lexo_aux(os.path.join(os.path.dirname(p), f)) for f in re.findall(r"\\@input\{([^}]*)\}", t))


def grup(s, i):
    """Brendia e grupit {...} që nis te s[i]."""
    n = 0
    for j in range(i, len(s)):
        n += (s[j] == "{") - (s[j] == "}")
        if n == 0:
            return s[i + 1:j]
    return s[i + 1:]


def numrat(aux, komanda):
    d = {}
    for m in re.finditer(r"\\%s\{([^}]*)\}\{" % komanda, aux):
        g = grup(aux, m.end() - 1)
        d[m[1]] = re.sub(r"\\[a-zA-Z]+\s*|[{}]", "", grup(g, 0) if g.startswith("{") else g)
    return d


def rreshtat(s):
    r"""Ndan formulën te \\, por jo brenda cases, matrix ose {...}."""
    pjeset, n, nis = [], 0, 0
    for m in re.finditer(r"\\begin\{|\\end\{|\\\\(?:\s*\[[^]]*\])?|\\[{}]|[{}]", s):
        if m[0].startswith("\\\\") and n == 0:
            pjeset.append(s[nis:m.start()])
            nis = m.end()
        n += {"\\begin{": 2, "{": 1, "}": -1}.get(m[0], 0)
    return pjeset + [s[nis:]]


def emri(head, komanda, vlera):
    m = re.search(r"\\(?:renewcommand\*?|newcommand\*?|def)\s*\{?\\%s\}?\s*\{([^}]*)\}" % komanda, head)
    return m[1] if m else vlera


def formulat(b, num):
    """Vë numrat e ekuacioneve me etiketë; Word-i s'i numëron vetë."""
    def me_numer(r):
        n = ["(%s)" % num.get(k, "??") for k in re.findall(r"\\label\{([^}]*)\}", r)]
        tag = re.search(r"\\tag(\*?)\{([^}]*)\}", r)
        if tag:
            n = [tag[2] if tag[1] else "(%s)" % tag[2]]
        r = re.sub(r"\\(?:label|tag\*?)\{[^}]*\}|\\(?:notag|nonumber)\b", "", r)
        return r.rstrip() + "".join(r"\qquad " + k for k in n)

    def nje(m):
        lloji, yll, trupi = m[1], m[2], m[3]
        if lloji == "equation":
            return r"\[" + me_numer(trupi) + r"\]"
        if lloji == "alignat":
            trupi = re.sub(r"^\s*\{\d+\}", "", trupi)
        mjedisi = {"gather": "gathered", "multline": "gathered", "eqnarray": "array"}.get(lloji, "aligned")
        rr = r"\\".join(me_numer(r) for r in rreshtat(trupi) if r.strip())
        return r"\[\begin{%s}%s%s\end{%s}\]" % (mjedisi, "{rcl}" if mjedisi == "array" else "", rr, mjedisi)

    b = re.sub(r"\\(?:begin|end)\{subequations\}", "", b)
    b = re.sub(r"(?s)\\begin\{(%s)(\*?)\}(.*?)\\end\{\1\2\}" % FORMULA, nje, b)
    b = re.sub(r"\\(?:notag|nonumber)\b", "", b)
    return b.replace(r"\colonequals", ":=")


def listat(b):
    """Ruan shkronjat e nënpikave dhe numrat që vazhdojnë nga lista e mëparshme."""
    b = re.sub(r"(\\(?:item|task)\*?\s*(?:\[[^]]*\]\s*)?)\\label\{[^}]*\}", r"\1", b)
    b = re.sub(r"\\begin\{tasks\}(\[[^]]*\])?(\(\d+\))?", lambda m: r"\begin{enumerate}[a)]", b)
    b = re.sub(r"\\begin\{exercises\}\{\d+\}|\\begin\{mylist\}", lambda m: r"\begin{enumerate}[(a)]", b)
    b = re.sub(r"\\end\{(?:tasks|exercises|mylist)\}", lambda m: r"\end{enumerate}", b)
    b = re.sub(r"\\task\b\*?", lambda m: r"\item ", b)
    b = re.sub(r"\\(?:begin|end)\{multicols\}(?:\{\d+\})?", "", b)

    def shenja(o, thellesia):
        m = re.search(r"label\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|[^],]*)", o)
        s = m[1] if m else re.sub(r"^\[|\]$", "", o)
        for a, z in ((r"\alph", "a"), (r"\Alph", "A"), (r"\roman", "i"), (r"\Roman", "I"), (r"\arabic", "1")):
            s = s.replace(a + "*", z)
        s = re.sub(r"\\[a-zA-Z]+\s*|[{}]", "", s).strip()
        return "[%s]" % s if re.fullmatch(r"\(?[aAiI1][).]*", s) else NIVELET[min(thellesia, 3)]

    stiva, fundit, pika, dalja, vendi = [], 0, 0, [], 0
    for m in re.finditer(r"\\begin\{(enumerate|itemize|description)\}\s*(\[(?:[^][{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\])?|"
                         r"\\end\{(?:enumerate|itemize|description)\}|\\item\b", b):
        s = m[0]
        dalja.append(b[vendi:m.start()])
        vendi = m.end()
        if m[1] == "enumerate":
            o, th = m[2] or "", sum(k[0] for k in stiva)
            nis = re.search(r"start\s*=\s*(\d+)", o)
            k = int(nis[1]) - 1 if nis else fundit if not th and "resume" in o else 0
            s = r"\begin{enumerate}" + shenja(o, th) + (r"\setcounter{enumi%s}{%d}" % ("i" * min(th, 3), k) if k else "")
            stiva.append([1, k])
        elif m[1]:
            stiva.append([0, 0])
            s = r"\begin{%s}" % m[1]
        elif s.startswith(r"\end"):
            e = stiva.pop() if stiva else [0, 0]
            if e[0] and not any(k[0] for k in stiva):
                fundit = e[1]
        else:
            if stiva:
                stiva[-1][1] += 1
            pika += 1
        dalja.append(s)
    return "".join(dalja) + b[vendi:], pika, fundit


def figurat(head, b, dosja, tmp, per_tu_pare):
    """Vizatimet TikZ dhe figurat PDF bëhen PNG, sepse Word-i s'i shfaq dot."""
    tikz = re.findall(r"(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", b)
    if tikz:
        t = os.path.join(tmp, "tikz.tex")
        open(t, "w", encoding="utf-8").write(
            head + "\\usepackage[active,tightpage]{preview}\\PreviewEnvironment{tikzpicture}\n\\begin{document}\n"
            + "\n\n".join(tikz) + "\n\\end{document}\n")
        if shutil.which("pdflatex") and shutil.which("pdftoppm"):
            subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode", "-output-directory", tmp, t],
                           cwd=dosja, capture_output=True)
            subprocess.run(["pdftoppm", "-r", "300", "-png", os.path.join(tmp, "tikz.pdf"), os.path.join(tmp, "tikz")],
                           capture_output=True)
        png = sorted(glob.glob(os.path.join(tmp, "tikz-*.png")))
        if len(png) == len(tikz):
            for v, p in zip(tikz, png):
                b = b.replace(v, r"\includegraphics{%s}" % p, 1)
        else:
            per_tu_pare.append("vizatime TikZ që nuk kaluan: %d. Futi si figura" % len(tikz))
    rruget = [""] + re.findall(r"\{([^{}]*)\}", (re.findall(r"\\graphicspath\{((?:\{[^{}]*\})*)\}", head + b) or [""])[0])

    def nje(m):
        for r in rruget:
            for z in ("", ".png", ".jpg", ".jpeg", ".pdf"):
                p = os.path.join(dosja, r, m[2].strip() + z)
                if os.path.isfile(p):
                    if p.lower().endswith(".pdf") and shutil.which("pdftoppm"):
                        q = os.path.join(tmp, "fig%d" % len(os.listdir(tmp)))
                        subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", p, q], capture_output=True)
                        p = q + ".png"
                    if p.lower().endswith((".png", ".jpg", ".jpeg")) and os.path.isfile(p):
                        return r"\includegraphics%s{%s}" % (m[1] or "", os.path.abspath(p))
        per_tu_pare.append("figura që nuk u gjet ose nuk u kthye: " + m[2])
        return m[0]
    return re.sub(r"\\includegraphics\*?\s*(\[[^]]*\])?\{([^}]*)\}", nje, b)


def mbishkrimet(b, aux, lista, mjediset, fjala):
    """Numri para mbishkrimit: Figura 1.2. ..., Tabela 3. ..."""
    n = iter(re.findall(r"\\@writefile\{%s\}\{\\contentsline \{\w+\}\{\\numberline \{([^}]*)\}" % lista, aux))

    def blloku(m):
        return re.sub(r"\\caption(\[[^]]*\])?\{", lambda k: r"\caption{%s %s. " % (fjala, next(n, "??")), m[0])
    return re.sub(r"(?s)\\begin\{(%s)\*?\}.*?\\end\{\1\*?\}" % mjediset, blloku, b)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    if not shutil.which("pandoc"):
        sys.exit("Mungon pandoc: https://pandoc.org/installing.html")
    src = os.path.abspath(sys.argv[1])
    baza, dosja = os.path.splitext(src)[0], os.path.dirname(src)
    out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else baza + ".docx"
    head, _, b = bashko(src, dosja).partition(r"\begin{document}")
    b = b.split(r"\end{document}")[0]
    aux, pare = lexo_aux(baza + ".aux"), []
    if not aux:
        pare.append("mungon skedari .aux: kompiloje dy herë me pdflatex dhe provo sërish")
    if re.search(r"\\documentclass(?:\[[^]]*\])?\{beamer\}", head):
        pare.append("skedari është Beamer: kornizat dalin si tekst i zakonshëm")
    num, cit = numrat(aux, "newlabel"), numrat(aux, "bibcite")
    shqip = "albanian" in head or b.count("ë") + b.count(r'\"e') > len(b) / 200
    liber = re.search(r"\\documentclass(?:\[[^]]*\])?\{(?:report|book|memoir|scr(?:book|reprt))\}", head)

    b = formulat(b, num)
    b = re.sub(r"\\eqref\*?\{([^}]*)\}", lambda m: "(%s)" % num.get(m[1].strip(), "??"), b)
    b = re.sub(r"\\(?:ref|cref|Cref|autoref)\*?\{([^}]*)\}",
               lambda m: ", ".join(num.get(k.strip(), "??") for k in m[1].split(",")), b)
    b = re.sub(r"\\(?:pageref|vref|nameref)\*?\{[^}]*\}", "??", b)

    if os.path.isfile(baza + ".bbl"):
        b = re.sub(r"\\bibliography\{[^}]*\}", lambda m: lexo(baza + ".bbl"), b)
    if cit or "thebibliography" in b:
        def citimi(m):
            n = ", ".join(cit.get(k.strip(), "??") for k in m[2].split(","))
            return "{[}%s%s{]}" % (n, ", " + m[1][1:-1] if m[1] else "")
        b = re.sub(r"\\(?:cite|citep|citet|citealp)\*?\s*(\[[^]]*\])?\{([^}]*)\}", citimi, b)
        b = re.sub(r"\\nocite\{[^}]*\}|\\bibliographystyle\{[^}]*\}|\\newblock\b", "", b)
        titulli = emri(head, "bibname" if liber else "refname", "Bibliografia" if shqip else "References")
        b = re.sub(r"\\begin\{thebibliography\}\{[^}]*\}",
                   lambda m: "\\%s*{%s}\n" % ("chapter" if liber else "section", titulli), b)
        b = re.sub(r"\\bibitem(?:\[(?:[^][]|\[[^]]*\])*\])?\{([^}]*)\}",
                   lambda m: "\n\n{[}%s{]} " % cit.get(m[1].strip(), "??"), b)
        b = b.replace(r"\end{thebibliography}", "")

    fig, tab = ("Figura", "Tabela") if shqip else ("Figure", "Table")
    b = mbishkrimet(b, aux, "lof", "figure|wrapfigure|sidewaysfigure", emri(head, "figurename", fig))
    b = mbishkrimet(b, aux, "lot", "table|longtable|wraptable|sidewaystable", emri(head, "tablename", tab))
    if shqip or "proofname" in head:
        prove = emri(head, "proofname", "Vërtetim")
        b = re.sub(r"\\begin\{proof\}(?!\s*\[)", lambda m: r"\begin{proof}[%s]" % prove, b)

    # Numrat që duhet të kenë teoremat, për krahasim me ata të pandoc-ut.
    pritet = []
    for mj, titulli in re.findall(r"\\newtheorem\{(\w+)\}(?:\[\w+\])?\{([^}]*)\}", head):
        for blloku in re.findall(r"(?s)\\begin\{%s\}(.*?)\\end\{%s\}" % (mj, mj), b):
            k = re.match(r"\s*(?:\[[^]]*\])?\s*\\label\{([^}]*)\}", blloku)
            if k and k[1] in num:
                pritet.append("%s %s" % (titulli, num[k[1]]))
    b, pika, fundit = listat(b)

    with tempfile.TemporaryDirectory() as tmp:
        b = figurat(head, b, dosja, tmp, pare)
        t = os.path.join(tmp, "word.tex")
        open(t, "w", encoding="utf-8").write(head + r"\begin{document}" + b + r"\end{document}")
        k = ["pandoc", t, "-f", "latex", "-o", out, "--resource-path", dosja]
        k += ["--number-sections"] if re.search(r"\{toc\}\{\\contentsline \{\w+\}\{\\numberline", aux) else []
        k += ["--toc", "-M", "toc-title=" + ("Përmbajtja" if shqip else "Contents")] if r"\tableofcontents" in b else []
        k += ["-M", "lang=sq-AL"] if shqip else []
        r = subprocess.run(k, capture_output=True, text=True)
        if r.returncode:
            sys.exit("pandoc nuk e ktheu dot skedarin:\n" + r.stderr[:2000])
        imazhe = len(re.findall(r"\\includegraphics", b))

    x = zipfile.ZipFile(out).read("word/document.xml").decode("utf-8")
    par = [unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))) for p in re.findall(r"(?s)<w:p[ >].*?</w:p>", x)]
    teksti = "\n".join(par).replace("\u00a0", " ")
    keq = [s for s in re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", x) if "\\" in s]
    if keq:
        pare.append("copa që mbetën si kod LaTeX: %d (%s)" % (len(keq), " | ".join(unescape(s)[:60] for s in keq[:5])))
    if "??" in teksti:
        pare.append("referenca pa numër, me shenjën ??: %d" % teksti.count("??"))
    ndryshe = [p for p in pritet if p not in teksti]
    if ndryshe:
        pare.append("teorema me numër tjetër nga PDF-ja: " + ", ".join(ndryshe[:8]))
    if x.count("<pic:pic") < imazhe:
        pare.append("figura që mungojnë në Word: %d nga %d" % (imazhe - x.count("<pic:pic"), imazhe))
    print("U shkrua %s" % out)
    print("Pika në lista: %d. Numri i fundit i listës kryesore: %d. Formula: %d. Figura: %d. Tabela: %d." % (
        pika, fundit, x.count("<m:oMath>"), x.count("<pic:pic"), x.count("<w:tbl>")))
    print("Për t'u parë:" if pare else "Asgjë e pazgjidhur. Krahasoje gjithsesi me PDF-në.")
    for p in pare:
        print("  - " + p)


if __name__ == "__main__":
    main()
