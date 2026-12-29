#!/usr/bin/env python3
"""Kontroll gjuhësor për tekste matematikore në shqip (.tex, .docx, .md, .txt).

Përdorimi:  python3 kontroll.py skedari [dosje me tekste të vjetra të autorit ...]

NORMA      gabime të mundshme: gjinia, nyja, "Le" pa "të", mungesa e ë-së
STILI      "një" dhe përemra vetorë të panevojshëm; shprehje të shqipes së drunjtë
           (sipas serisë së Ardian Vehbiut te Peizazhe të fjalës, 2008-2009)
TERMAT     dy variante për të njëjtin nocion brenda të njëjtit tekst
FJALË      fjalë që nuk gjenden në tekstet e vjetra: gabim shtypi, fjalë e
           shpikur ose term i ri (vetëm kur jepen dosje)

Çdo gjetje është pyetje, jo vendim: lexoje fjalinë para se ta ndryshosh.
Te .docx numrat janë paragrafë, te skedarët e tjerë janë rreshta.
"""
import glob
import os
import re
import sys
import unicodedata
import zipfile
from html import unescape

# Emra mashkullorë me shumës në -e: në shumës marrin femërore.
E = ("limite|funksione|integrale|intervale|vargje|ekuacione|polinome|sisteme|elemente|probleme|ushtrime|"
     "përkufizime|rezultate|kritere|barazime|mosbarazime|shënime|transformime|kushte|raste|grupe|kënde|"
     "segmente|diagrame|minimume|maksimume|supremume|infimume")
# Emra femërorë që dalin shpesh pas numrit tre ose tri.
F = ("pika|pjesë|zgjidhje|rrënjë|vlera|mënyra|kufiza|brinjë|faqe|drejtëza|bashkësi|teorema|matrica|"
     "ndryshore|shuma|seri")
MATEMATIKANE = ("Banach|Bernoulli|Bolzano|Cantor|Cauchy|Darboux|Fermat|Fourier|Gauss|Green|Heine|Hilbert|L'Hôpital|"
               "Hôpital|Lagrange|Laplace|Leibniz|Newton|Riemann|Rolle|Schwarz|Stokes|Taylor|Weierstrass")

NORMA = [
    # Le x një numër -> Le të jetë x një numër
    r"(?-i:(?<!\w)Le (?!të\b|ta\b|t['’ʼ]|tua\b)\S+)",
    # limitet e mëposhtëm -> limitet e mëposhtme
    rf"\b(?:{E})(?:t|ve|vet)? (?:\w+isht )?(?:e|të) (?:\w+ëm|hapur|mbyllur|kufizuar|caktuar|pacaktuar|përcaktuar|"
    r"dhënë|njohur|barabartë|njëjtë|dyfishtë|trefishtë|thjeshtë|plotë|tillë)\b",
    # funksione linearë -> funksione lineare
    rf"\b(?:{E})(?:t|ve|vet)? \w{{2,}}(?:al|ar|or|ik|iv|on|ent|ant)ë\b",
    # numra reale -> numra realë
    r"\bnumra(?:t|ve|vet)? (?:reale|natyrore|racionale|iracionale|komplekse|pozitive|negative)\b",
    r"\b(?:numra|vektorë|operatorë|shembuj)(?:t|ve|vet)? (?:\w+isht )?(?:e|të) "
    r"(?:\w+(?:shme|htme|rme)|plota|dhëna|njëjta|barabarta|pavarura|varura|kufizuara)\b",
    # f është e vazhdueshme -> f është i vazhdueshëm
    r"(?-i:\$\s?[fghFGuvyφϕψ](?:_\w|_\{[^}]*\}|'|\([^$)]*\))*\s?\$) (?:është )?(?:\w+isht )?"
    r"e (?:vazhdueshme|derivueshme|diferencueshme|integrueshme)\b",
    # funksion i vazhduar -> funksion i vazhdueshëm
    r"\bfunksion\w*(?: \$[^$]*\$)?(?: është| janë)? (?:i|e|të) vazhduar\w*",
    # konvergjon pikësisht -> konvergjon në mënyrë pikësore
    r"\b(?:konvergj\w+|kufizuar\w*) pikësisht\b|\bpikësisht (?:konvergjent\w*|(?:i|e|të) kufizuar\w*)",
    # bashkësi hapura -> bashkësi të hapura
    r"\b(?:bashkësi|bashkësish|pika|pikave|pikës) (?:hapura|mbyllura|lidhura|kufizuara|brendshme|skajshme)\b",
    # minimumët -> minimumet
    r"\b(?:minimum|maksimum|supremum|infimum)ë(?:t|ve|vet)?\b",
    # në shqip të saktë -> në shqipe të saktë, në shqipen standarde
    r"\bnë shqip të (?:saktë|pastër|mirë|rregullt|qartë|bukur|kulluar|përpiktë|njëtrajt\w+)\b",
    # metej -> më tej
    r"\b(?:metej|mëtej|m['’]etej)\b",
    # uljea -> ulja, si zgjidhje, zgjidhja
    r"(?-i:\b[A-ZÇË]?[a-zçë]+jea\b)",
    # deri sa arrin -> derisa arrin
    r"\bderi sa\b",
    # rrënjë jo reale -> rrënjë joreale
    r"\bjo (?:real|konstant|bosh|negativ|zero|homogjen|linear|periodik)\w*",
    # tekst pa ë
    r"\b(?:eshte|jane|nje|bashkesi\w*|perkufizim\w*|vertetim\w*)\b",
]

# Përemra vetorë kryefjalë: mbaresa e foljes e tregon vetë vetën.
NDIHMESE = r"(?:(?:nuk|do|mund|duhet|të|ta|e|i) )*"
PEREMRA = [rf"\bunë {NDIHMESE}\w+", rf"\bti {NDIHMESE}\w+(?:n|sh)\b", rf"\bne {NDIHMESE}\w+(?:më|mi)\b",
           rf"\bju {NDIHMESE}\w+ni\b"]

# Shqipja e drunjtë: (shprehja, çfarë mund të vihet në vend të saj). Janë këshilla, jo gabime.
DRURI = [
    (r"\bnë raport me\b", "ndaj, krahasuar me"),
    (r"\bnë drejtim të\b", "drejt, ndaj"),
    (r"\bnë mungesë\b", "pa, kur mungon"),
    (r"\bnë pamundësi\b", "pa mundur"),
    (r"\bnë mënyrë (?!që\b|pikësore\b|të vetme\b)(?:(?:të|shumë) )*\w+", "ndajfolje, ose me + emër"),
    (r"\bfakti[nt]? (?:që|se)\b", "që, meqë, sepse"),
    (r"\bproces(?:i|in|it) (?:i|e|të) \w+(?:imit|jes|ies)\b", "vetëm emri: integrimi"),
    (r"\bçështj(?:a|en|es) (?:e|së) \w+", "vetëm emri"),
    (r"\b(?:kryej\w*|kryen|kryhe\w*|bëjmë|bëhet|bëhen|realizo\w*) (?:një )?\w{4,}(?:imi|imin|imet|jen)\b",
     "folja e thjeshtë: njehsojmë, zëvendësojmë"),
    (r"\b(?:nëpërmjet|përmes|me anë të) (?:përdorimit|zbatimit|njehsimit|llogaritjes|zëvendësimit|shqyrtimit|"
     r"vërtetimit|integrimit|derivimit|shumëzimit|pjesëtimit|zgjidhjes)\b", "duke + folje: duke përdorur"),
    (r"\bvazhdon të mbetet\b", "mbetet"),
    (r"\b(?:është|janë) (?:i|e|të) (?:varur\w*|përbërë\w*) nga\b", "varet nga, përbëhet nga"),
    (r"\bështë e (?:njohur|ditur) (?:se|që)\b", "dihet se"),
    (r"\b(?:i cili|e cila|të cilët|të cilat) (?:është|janë) (?:i|e|të)\b", "hiqe: funksioni f, i vazhdueshëm"),
]

# (nocioni, termi i rekomanduar, varianti)
TERMAT = [
    ("mosbarazim / pabarazi", r"\bmosbarazim", r"\bpabarazi"),
    ("barazim / barazi", r"\bbarazim", r"\bbarazi(?!m)"),
    ("marrëveshje / konventë", r"\bmarrëveshj", r"\bkonvent"),
    ("rrethinë / fqinjësi", r"\brrethin", r"\bfqinjësi"),
    ("tregues / indeks", r"\btregues", r"\bindeks"),
    ("kufizë / term", r"\bkufiz(?:ë|a|ën|ës|at|ave|ash)\b", r"\bterm(?:i|a|at|ave|in|it|ash)\b"),
    ("supremum / superior", r"\bsupremum|\binfimum", r"(?<!limiti\s)\b(?:superior|inferior)"),
    ("shëmbëllim / imazh", r"\bshëmbëllim", r"\bimazh"),
    ("pjesë-pjesë / copë-copë", r"\bpjesë-pjesë", r"\bcopë-copë"),
    ("zgjerim / zgjatim", r"\bzgjerim|\bzgjerohe", r"\bzgjatim|\bzgjate"),
    ("rrjedhim / pasojë", r"\brrjedhim(?!isht)", r"(?<!si\s)\bpasoj[ëa]"),
    ("shtyllë / kolonë", r"\bshtyll", r"\bkolon[ëa]"),
    ("ndërrimtar / komutativ", r"\bndërrimtar", r"\bkomut"),
    ("gradë / shkallë", r"\b(?:polinom|ekuacion)\w* (?:i|të|e) gradës", r"\b(?:polinom|ekuacion)\w* (?:i|të|e) shkallës"),
    ("vlera fillestare / Cauchy", r"\bvlerës fillestare", r"\bproblem\w* (?:(?:i|të|e) )?(?:Cauchy|Koshi)"),
    ("i pashtjellur / i nënkuptuar", r"\bpashtjellur", r"\bnënkuptuar"),
    ("seri polinomiale / seri fuqish", r"\bseri\w* polinomi?ale", r"\bseri\w* (?:të |e )?fuqi"),
    ("elips / elipsë", r"\belips(?:i|it|in|e|et|eve)?\b", r"\belips(?:a|ë|ën|ës|ave)\b"),
    ("teorema Rolle / Rolle-it", rf"\b(?:teorem|formul|mosbarazim|kriter|identitet|shpërndarj)\w* (?:{MATEMATIKANE})\b(?!-)",
     rf"\b(?:{MATEMATIKANE})-(?:it|ut|së|in|un|n)\b"),
    ("tre / tri para emrave femërorë", rf"\btre (?:{F}|{E})\w{{0,2}}\b", rf"\btri(?:a)? (?:{F}|{E})\w{{0,2}}\b"),
    ("arctg / arctan", r"\barctg\b", r"\barctan\b"),
]


def lexo(p):
    """Kthen tekstin e skedarit; formulat e Word-it dalin midis shenjave $."""
    if p.lower().endswith(".docx"):
        x = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
        x = re.sub(r"(?s)<m:oMath[ >].*?</m:oMath>",
                   lambda m: "<w:t>$" + "".join(re.findall(r"<m:t(?: [^>]*)?>([^<]*)", m[0])) + "$</w:t>", x)
        par = re.findall(r"(?s)<w:p[ >].*?</w:p>", x)
        t = "\n".join(unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", q))) for q in par)
    else:
        t = open(p, encoding="utf-8", errors="replace").read()
        if p.lower().endswith(".tex"):
            t = re.sub(r"(?<!\\)%.*", "", t)
            t = re.sub(r'\\"\s*(?:\{([eE])\}|([eE]))', lambda m: {"e": "ë", "E": "Ë"}[m[1] or m[2]], t)
            t = re.sub(r"\\c(?:\s*\{([cC])\}|\s+([cC])\b)", lambda m: {"c": "ç", "C": "Ç"}[m[1] or m[2]], t)
    return unicodedata.normalize("NFC", t)


def fjalet(t):
    return set(re.findall(r"[^\W\d_]{4,}", re.sub(r"\$[^$]*\$|\\[a-zA-Z]+|\{[a-z*]+\}", " ", t).lower()))


def gjej(p, t, flags=re.I):
    return re.finditer(p.replace(" ", r"\s+"), t, flags)  # fraza mund të kalojë në rreshtin tjetër


def shkruaj(titulli, rregullat, t):
    gjetje = {}
    for p in rregullat:
        for m in gjej(p, t):
            gjetje.setdefault(" ".join(m[0].split()), []).append(t.count("\n", 0, m.start()) + 1)
    print(f"{titulli}: {sum(map(len, gjetje.values()))}")
    for s, r in sorted(gjetje.items(), key=lambda g: g[1][0]):
        print(f"  {', '.join(map(str, r[:8]))}{' …' if len(r) > 8 else ''}: {s}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    t = lexo(sys.argv[1])
    shkruaj("NORMA, gabime të mundshme", NORMA, t)
    shkruaj("STILI, përemra që mund të hiqen", PEREMRA, t)
    druri = {}
    for p, k in DRURI:
        for m in gjej(p, t):
            druri.setdefault((" ".join(m[0].lower().split()), k), []).append(t.count("\n", 0, m.start()) + 1)
    print(f"STILI, shqipe e drunjtë: {sum(map(len, druri.values()))}")
    for (s, k), r in sorted(druri.items(), key=lambda g: g[1][0]):
        print(f"  {', '.join(map(str, r[:8]))}{' …' if len(r) > 8 else ''}: {s} → {k}")
    gjitha = re.findall(r"[^\W\d_]+", re.sub(r"\$[^$]*\$|\\[a-zA-Z]+|https?://\S+", " ", t).lower())
    nje = 100 * gjitha.count("një") / max(len(gjitha), 1)
    if nje > 1.5 and len(gjitha) > 80:
        print(f"  “një” del {nje:.1f} herë për 100 fjalë; zakonisht mjafton rreth 1. Hiq ato që përkthejnë “a”")
    dy = []
    for emri, a, b in TERMAT:
        n, k = (len(list(gjej(p, t))) for p in (a, b))
        if n and k:
            dy.append(f"  {emri}: {n} dhe {k}")
    print(f"TERMAT, nocione me dy variante: {len(dy)}", *dy, sep="\n")
    te_vjetra = set()
    for d in sys.argv[2:]:
        for f in glob.glob(os.path.join(d, "**", "*"), recursive=True):
            if f.lower().endswith((".tex", ".docx", ".md", ".txt")) and not os.path.samefile(f, sys.argv[1]):
                try:
                    te_vjetra |= fjalet(lexo(f))
                except (OSError, KeyError, zipfile.BadZipFile):
                    pass
    if te_vjetra:
        reja = sorted(fjalet(t) - te_vjetra)
        print(f"FJALË që nuk gjenden në tekstet e vjetra: {len(reja)}", ", ".join(reja), sep="\n  ")


if __name__ == "__main__":
    main()
