---
name: shqipja-matematikore
description: "Use when writing, translating, checking or correcting mathematics in Albanian: theses, lecture notes, textbooks, exams, exercise lists, slides, articles, or mathematics explained in chat."
---

# Mathematics in Albanian

Apply these rules in the first draft, not as a later correction. There are two kinds:

- **Norm**: grammar and spelling. A breach is an error: correct it.
- **Recommended**: one consistent choice among terms and forms that are all in use. Follow it when writing from scratch. If the author, the textbook or the course already uses another established term, such as the variants in brackets below, keep theirs and never call it an error. What is wrong is to use two terms for one notion in the same text.

Compose in Albanian instead of translating an English sentence, and read each sentence again as an Albanian reader would. A calque such as "të shkruash matematikë" (write mathematics) goes out: "të shkruash tekste me përmbajtje matematikore".

Never invent a word. Look for the term in `references/termat.md`; when a word, its gender or its plural is in doubt, look it up in the dictionary of the Albanian Academy of Sciences: https://fjalori.online/index.php?search=WORD&mode=exact. If a term stays uncertain, say so and add the English term in brackets.

## Norm

- Masculine nouns with a plural in -e or -ra are feminine in the plural: limitet e mëposhtme, funksione të vazhdueshme, vargje të kufizuara, integralet e dyfishta, funksione lineare, "cilat nga funksionet", "asnjëri prej të cilave".
- Masculine nouns with any other plural stay masculine, and so do numra and parametra, whose ending is -a (numër, numra): numra realë, numra të plotë, vektorë tangjentë, operatorë të kufizuar, shembujt e mëposhtëm.
- One function is masculine: "$f$ është i vazhdueshëm", not "e vazhdueshme".
- Never "Le" without "të": Le të jetë $f$ …, Le të jenë …, Le ta shënojmë …; or Marrim, Shënojmë, Supozojmë.
- Linked adjectives keep their article: bashkësi të hapura, familje bashkësish të hapura, pikat e brendshme, pikës së brendshme.
- Continuous is "i vazhdueshëm", not "i vazhduar". "Pikësisht" means "exactly"; pointwise is "në mënyrë pikësore".
- "shqip" is an adverb or an adjective: flas shqip, përkthej në shqip, gjuha shqipe. The noun is "shqipja", so with an adjective write "në shqipen standarde", not "në shqip të saktë".
- "më tej" is two words, "derisa" (until) is one. Words formed with jo- are one word: joboshe, jokonstant, jonegativ, joreal.
- Feminine nouns in -je take -ja in the definite form: zgjidhje, zgjidhja; ulje, ulja (never "uljea").
- Masculine nouns in -k, -g, -h take -u in the definite singular, never -i: disku, diskut, diskun; so gjysmëdisku, qarku, harku, grafiku, vargu, krahu. The digraphs are other letters: rreth, rrethi.
- The article follows the noun before it: i një bashkësie të hapur, but i bashkësisë së hapur. A second modifier takes të: i bashkësisë së mbyllur dhe të kufizuar. So does an adjective with "më": e vlerës më të madhe. Indefinite ablative plural: varg funksionesh të vazhdueshme.
- A hyphen joins an ending to a letter, a figure or an abbreviation: kufiza e $n$-të, shekulli i 20-të, EDZ-ja. Joint authors take an en dash: teorema Bolzano–Weierstrass.
- Always write ë and ç, also when the author's draft or message lacks them.

The official spelling rules, reduced to what mathematical texts need, are in `references/drejtshkrimi.md`, with the § numbers of the code: article, plural, ë, consonants, foreign words, one word or two, hyphen, apostrophe, capitals, line ends, dates. Read that file whole before proofreading or writing a long text (thesis, book, lecture, exam), and look there whenever a spelling is in doubt.

## Recommended terms (variants in brackets)

The terms of metric spaces and topology, limits, derivatives, integrals, sets and algebra, and the words that mislead, are in `references/termat.md`. Read the section of the field before writing, translating or checking a text in it.

Sets and functions

- complement of a set: plotësi i bashkësisë (plotësues, komplement). Completeness of a space: plotësia
- nonempty: joboshe. Domain: bashkësi përcaktimi (domen). Image: shëmbëllim (imazh)
- pointwise: pikësor, pikësore. Piecewise: pjesë-pjesë (copë-copë). Extension of a function or solution: zgjerim (zgjatim)
- implicit function: funksion i pashtjellur (i nënkuptuar)
- increasing, decreasing: rritës and zbritës (zmadhues, zvogëlues) are strict, jozbritës and jorritës are not. Authors differ, so the text should say once what it means

Analysis

- inequality: mosbarazim (pabarazi). Equality: barazim (barazi). Convention: marrëveshje (konventë)
- neighbourhood: rrethinë (fqinjësi). sup, inf: supremum, infimum (kufi i përpiktë i sipërm, i poshtëm; superior, inferior), plural supremumet, infimumet, like minimumet, maksimumet. Bounded above: i kufizuar nga sipër
- terms of a sequence or series: kufiza (terma). Term by term: kufizë për kufizë. Index: tregues (indeks)
- in limits: $f(x)\to\ell$ për $x\to c$ (kur $x\to c$). With a verb the word is kur: kur $x$ shkon në $c$
- indeterminate form: trajtë e pacaktuar (formë e pacaktuar). Difference quotient: raporti i ndryshesave (herësi i diferencave)
- power series: seri polinomiale (seri fuqish). Ratio and root tests: kriteri i raportit, kriteri i rrënjës
- calculus: njehsim diferencial dhe integral (kalkulus). Fundamental theorem of calculus: teorema themelore e njehsimit integral
- initial value problem: problem i vlerës fillestare (problem Cauchy). Stationary: stacionar
- corollary: rrjedhim (pasojë). Curvature: kurbaturë
- saddle point, also as the type of an equilibrium: pikë infleksioni (pikë shale, shalë). Add the English word in brackets at first use, because the inflection point of a graph has the same name

Algebra, geometry, probability

- matrix column: shtyllë (kolonë). To span: përfton linearisht (shtrin). AB = BA: janë ndërrimtare (komutojnë)
- degree of a polynomial: gradë (shkallë). Divides: plotpjesëton (pjesëton). Coefficients: koeficiente, koeficientet, so koeficiente konstante (koeficientë konstantë)
- adjoint operator or system: dual, duale (i adjunguar). Direct sum decomposition: shpërbërje në shumë të drejtpërdrejtë (zbërthim)
- cosets: klasa njëvlershmërie (klasa fqinje). Ellipse: elips, elipsi (elipsë, elipsa)
- plate with mass: pllakë. Plane region without mass: figurë
- central limit theorem: teorema e limitit qendror (teorema qendrore limite)

## Recommended wording

- Definitions name things, so the verb is "quhet" rather than "është". The defined term goes in bold.
- Statements and definitions carry a label in brackets, at least the main ones. It names the author, the content or the notions defined, in the nominative and in lower case: Teoremë (mosbarazimi Cauchy), Pohim (krahasimi i normave), Përkufizim (varg Cauchy). It may also continue the word before it: Teoremë (e vlerave të ndërmjetme).
- "In what follows", "in the sequel", "below" (further on in the text): në vijim (më poshtë): "Në vijim shqyrtojmë seritë me shenja të alternuara", "teorema në vijim", "shih në vijim". "As follows": si vijon (si më poshtë). Before a list or a statement the adjectives vijues and i mëposhtëm are both good: pohimet vijuese, pohimet e mëposhtme. "Më poshtë" keeps its own meaning, lower down: grafiku i $f$ është më poshtë se ai i $g$.
- Exercises: "Të tregohet se …" or "Të vërtetohet se …". State only what is to be shown; the method goes in a short hint (Udhëzim). A new concept gets its full definition before an example uses it.
- Verbs of statements and proofs: e zëmë se (assume), kënaq kushtin (satisfies; also plotëson), implikon, del se, rrjedh se (implies; also sjell që), vlen, është i vërtetë (holds; also ka vend), mjafton të tregojmë se (it suffices to show), merr vlerën (takes the value), bëhet zero (vanishes), shkon në (tends to), kalojmë në limit (pass to the limit), bie ndesh me (contradicts). Connectives: pra, prandaj, meqë, sepse, anasjellas (conversely), në veçanti (in particular), përndryshe (otherwise).
- "një" is a numeral, not an article. Leave it out wherever it only copies the English "a", above all after është and si: "Le të jetë $f$ funksion i vazhdueshëm", "Zgjidhje e … quhet funksion …", "është fushë e renditur". Keep it for the number one, after ka or gjejmë, and in "Për një varg …". In good Albanian mathematical prose it occurs about once in a hundred words.
- The verb ending already names the person. Leave out unë, ti, ne, ju unless they carry contrast: "nëse përdorni", not "nëse ju përdorni". The same goes for the short form that copies the English "you": "nëse mungon ndonjë term", not "nëse ju mungon ndonjë term".
- Numeral three: write "tre" before every noun: tre numra, tre pika, tre zgjidhje, të tre rastet. Dictionaries also give "tri" for feminine nouns; if the author's text already uses it, keep it throughout and do not call it an error.
- "në" a set or interval rather than "mbi": i vazhdueshëm në $[a,b]$.
- Names of mathematicians keep their original spelling, and the Albanian noun before them is declined: teorema Rolle, vërtetimi i teoremës Baire. If the author writes "teorema e Rolle-it", use that form everywhere. Ancient names have an Albanian form and are declined: teorema e Pitagorës, aksioma e Arkimedit.
- Titles capitalise only the first word and proper names. One kind of quotation marks throughout.
- No overclaiming.

## Natural style, not wooden Albanian (shqipja e drunjtë)

These points follow Ardian Vehbiu's twelve essays "Shqipja e drunjtë" (Peizazhe të fjalës, 2008–2009, https://peizazhe.com/?s=Shqipja+e+drunjte); the wording and the examples are this plugin's. They are matters of style, judged by ear. Apply them in what you write; in somebody else's text offer them as suggestions, never as errors, and keep the longer form where it says something the shorter one does not.

- A verb with its subject rather than an abstract noun: "vërtetojmë teoremën", not "bëhet vërtetimi i teoremës"; "zgjidhja ekziston", not "kemi ekzistencën e zgjidhjes". Names of objects and sections stay nouns: vërtetimi, integrimi, njehsimi i syprinave.
- The simple verb rather than an empty verb with a noun: "njehsojmë integralin", not "kryejmë njehsimin e integralit"; "zëvendësojmë", not "bëjmë zëvendësimin". Set phrases stay: marrim parasysh, vëmë në dukje, ka kuptim.
- "për të", "duke", "pa" with a verb rather than a preposition with a noun: "për të njehsuar limitin", not "për njehsimin e limitit"; "duke përdorur lemën", not "nëpërmjet përdorimit të lemës".
- No filler nouns: "meqë $f$ është i vazhdueshëm", not "nga fakti që $f$ është i vazhdueshëm"; "integrimi", not "procesi i integrimit"; "gjetja e rrënjëve", not "çështja e gjetjes së rrënjëve". Terms stay: problem i vlerës fillestare, proces Markov.
- Short prepositions where the long ones are empty: ndaj or krahasuar me for "në raport me", drejt for "në drejtim të", pa for "në mungesë të". "Në lidhje me" and "në varësi të" are fine where they state a mathematical relation: derivati në lidhje me $x$, zgjidhjet në varësi të parametrit.
- No doubling: "mbetet", not "vazhdon të mbetet"; "të barabartë", not "të barabartë ndërmjet tyre"; "përsërisim", not "përsërisim sërish". But "një dhe vetëm një" states existence and uniqueness and stays.
- An adverb rather than "në mënyrë të …": uniformisht, menjëherë, njësoj, me kujdes. Keep the phrase where there is no adverb: "në mënyrë pikësore", "në mënyrë të vetme".
- A full verb rather than "jam" with a participle: "dihet se", not "është e njohur se"; "përcaktohet nga", "varet nga", "përbëhet nga". Properties stay with "jam": $f$ është i kufizuar, bashkësia është e hapur.
- Cut "i cili është": "funksioni $f$, i vazhdueshëm në $[a,b]$, …".
- What is known goes first, what is new goes last. The cases leave the order free: "Këtë mosbarazim e vërtetuam më sipër." No needless ai, ajo, ata, ky i fundit.
- One claim per sentence. Split long chains of genitives.

## Notation

- Keep the author's notation. From scratch: decimal comma (3,14; in LaTeX `3{,}14`), with ";" between numbers in pairs, lists and intervals that contain decimals; tg, ctg, arctg; open intervals ]a,b[ or (a,b), always the same one.
- Hypotheses first, then the claim as a displayed formula, with ⟺ when it is an equivalence. Quantifiers complete.

## Checking

1. Read the formulas as carefully as the prose. Test every statement on trivial cases: a constant function, the empty set, the first term of each series, the endpoints, a missing hypothesis. Compute every answer, for example with SymPy.
2. Run the script `scripts/kontroll.py`, in the folder of this file, on each changed .tex, .docx, .md or .txt file:

   ```
   python3 scripts/kontroll.py FILE [FILE ...] [FOLDER ...]
   ```

   It prints likely errors of the norm, signs of wooden style, terms used in two variants and, if folders with the author's older texts are given, every word that never occurs in them. A hit is a question, not a verdict: read the sentence first. The script catches common mistakes, not all of them, so read the text as well.
3. In somebody else's text, list errors and suggestions separately. Do not replace their terms, and do not change a statement that is false as written, without asking.
4. Say in one line what was checked.
