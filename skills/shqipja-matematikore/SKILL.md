---
name: shqipja-matematikore
description: "Use when writing, translating, checking or correcting mathematics in Albanian: theses, lecture notes, textbooks, exams, exercise lists, slides, articles, or mathematics explained in chat."
---

# Mathematics in Albanian

Apply these rules in the first draft, not as a later correction. There are two kinds:

- **Norm**: grammar and spelling. A breach is an error: correct it.
- **Recommended**: one consistent choice among terms and forms that are all in use. Follow it when writing from scratch. If the author, the textbook or the course already uses another established term, such as the variants in brackets below, keep theirs and never call it an error. What is wrong is to use two terms for one notion in the same text.

Compose in Albanian instead of translating an English sentence, and read each sentence again as an Albanian reader would. A calque such as "të shkruash matematikë" (write mathematics) goes out: "të shkruash tekste me përmbajtje matematikore".

Never invent a word. When a word, its gender or its plural is in doubt, look it up in the dictionary of the Albanian Academy of Sciences: https://fjalori.online/index.php?search=WORD&mode=exact. If a term stays uncertain, say so and add the English term in brackets.

## Norm

- Masculine nouns with a plural in -e or -ra are feminine in the plural: limitet e mëposhtme, funksione të vazhdueshme, vargje të kufizuara, integralet e dyfishta, funksione lineare, "cilat nga funksionet", "asnjëri prej të cilave".
- Masculine nouns with any other plural stay masculine, and so do numra and parametra, whose ending is -a (numër, numra): numra realë, numra të plotë, vektorë tangjentë, operatorë të kufizuar, shembujt e mëposhtëm.
- One function is masculine: "$f$ është i vazhdueshëm", not "e vazhdueshme".
- "tri" before feminine nouns and before the -e/-ra plurals (tri pika, tri zgjidhje, tri funksione, të tria rastet); "tre" before masculine ones (tre numra).
- Never "Le" without "të": Le të jetë $f$ …, Le të jenë …, Le ta shënojmë …; or Marrim, Shënojmë, Supozojmë.
- Linked adjectives keep their article: bashkësi të hapura, familje bashkësish të hapura, pikat e brendshme, pikës së brendshme.
- Continuous is "i vazhdueshëm", not "i vazhduar". "Pikësisht" means "exactly"; pointwise is "në mënyrë pikësore".
- "shqip" is an adverb or an adjective: flas shqip, përkthej në shqip, gjuha shqipe. The noun is "shqipja", so with an adjective write "në shqipen standarde", not "në shqip të saktë".
- "më tej" is two words. Words formed with jo- are one word: joboshe, jokonstant, jonegativ.
- Always write ë and ç, also when the author's draft or message lacks them.

## Recommended terms (variants in brackets)

Sets and functions

- complement of a set: plotësi i bashkësisë (plotësues, komplement). Completeness of a space: plotësia
- nonempty: joboshe. Domain: bashkësi përcaktimi (domen). Image: shëmbëllim (imazh)
- pointwise: pikësor, pikësore. Piecewise: pjesë-pjesë (copë-copë). Extension of a function or solution: zgjerim (zgjatim)
- implicit function: funksion i pashtjellur (i nënkuptuar)
- increasing, decreasing: rritës and zbritës are strict, jozbritës and jorritës are not. Authors differ, so the text should say once what it means

Analysis

- inequality: mosbarazim (pabarazi). Equality: barazim (barazi). Convention: marrëveshje (konventë)
- neighbourhood: rrethinë (fqinjësi). sup, inf: supremum, infimum (superior, inferior), plural supremumet, infimumet, like minimumet, maksimumet. Bounded above: i kufizuar nga sipër
- terms of a sequence or series: kufiza (terma). Term by term: kufizë për kufizë. Index: tregues (indeks)
- indeterminate form: trajtë e pacaktuar (formë e pacaktuar). Difference quotient: raporti i ndryshesave (herësi i diferencave)
- power series: seri polinomiale (seri fuqish). Ratio and root tests: kriteri i raportit, kriteri i rrënjës
- calculus: njehsim diferencial dhe integral (kalkulus). Fundamental theorem of calculus: teorema themelore e njehsimit integral
- initial value problem: problem i vlerës fillestare (problem Cauchy). Stationary: stacionar
- corollary: rrjedhim (pasojë). Curvature: kurbaturë

Algebra, geometry, probability

- matrix column: shtyllë (kolonë). To span: përfton linearisht (shtrin). AB = BA: janë ndërrimtare (komutojnë)
- degree of a polynomial: gradë (shkallë). Divides: plotpjesëton (pjesëton)
- adjoint operator or system: dual, duale (i adjunguar). Direct sum decomposition: shpërbërje në shumë të drejtpërdrejtë (zbërthim)
- cosets: klasa njëvlershmërie (klasa fqinje). Ellipse: elips, elipsi (elipsë, elipsa)
- plate with mass: pllakë. Plane region without mass: figurë
- central limit theorem: teorema e limitit qendror (teorema qendrore limite)

## Recommended wording

- Definitions name things, so the verb is "quhet" rather than "është". The defined term goes in bold.
- Exercises: "Të tregohet se …" or "Të vërtetohet se …". State only what is to be shown; the method goes in a short hint (Udhëzim). A new concept gets its full definition before an example uses it.
- "një" is a numeral, not an article. Leave it out wherever it only copies the English "a": "Le të jetë $f$ funksion i vazhdueshëm", "Zgjidhje e … quhet funksion …", "është fushë e renditur". Keep it for the number one, after ka or gjejmë, and in "Për një varg …". In good Albanian mathematical prose it occurs about once in a hundred words.
- The verb ending already names the person. Leave out unë, ti, ne, ju unless they carry contrast: "nëse përdorni", not "nëse ju përdorni". The same goes for the short form that copies the English "you": "nëse mungon ndonjë term", not "nëse ju mungon ndonjë term".
- "në" a set or interval rather than "mbi": i vazhdueshëm në $[a,b]$.
- Names of mathematicians keep their original spelling, and the Albanian noun before them is declined: teorema Rolle, vërtetimi i teoremës Baire. If the author writes "teorema e Rolle-it", use that form everywhere. Ancient names have an Albanian form and are declined: teorema e Pitagorës, aksioma e Arkimedit.
- Titles capitalise only the first word and proper names. One kind of quotation marks throughout.
- Plain verbs instead of officialese: "vlerësoj", not "kryej vlerësimin e". No overclaiming.

## Notation

- Keep the author's notation. From scratch: decimal comma (3,14; in LaTeX `3{,}14`), with ";" between numbers in pairs, lists and intervals that contain decimals; tg, ctg, arctg; open intervals ]a,b[ or (a,b), always the same one.
- Hypotheses first, then the claim as a displayed formula, with ⟺ when it is an equivalence. Quantifiers complete.

## Checking

1. Read the formulas as carefully as the prose. Test every statement on trivial cases: a constant function, the empty set, the first term of each series, the endpoints, a missing hypothesis. Compute every answer, for example with SymPy.
2. Run the script `scripts/kontroll.py`, in the folder of this file, on each changed .tex, .docx, .md or .txt file:

   ```
   python3 scripts/kontroll.py FILE [FOLDER ...]
   ```

   It prints likely errors of the norm, terms used in two variants and, if folders with the author's older texts are given, every word that never occurs in them. A hit is a question, not a verdict: read the sentence first. The script catches common mistakes, not all of them, so read the text as well.
3. In somebody else's text, list errors and suggestions separately. Do not replace their terms, and do not change a statement that is false as written, without asking.
4. Say in one line what was checked.
