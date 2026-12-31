<img src=".claude-plugin/icon.png" alt="∀ë" width="96" align="right">

# Matematika shqip

**Matematika shqip** ndihmon për të hartuar tekste me përmbajtje matematikore në shqipen standarde, me stil të kujdesshëm dhe me terminologji të njëtrajtshme. Është plugin për Claude dhe u shërben studentëve për temën e diplomës, mësuesve dhe pedagogëve për leksionet dhe provimet, përkthyesve dhe redaktorëve.

Claude e njeh matematikën, por shqipja e tij shpesh çalon: përkthen fjalë për fjalë nga anglishtja, gabon gjininë e emrave në shumës dhe brenda së njëjtës faqe përdor dy terma për të njëjtin nocion. Plugin-i i jep rregullat që i mungojnë dhe programin që kontrollon tekstin.

Rregullat mbështeten te “Drejtshkrimi i gjuhës shqipe” dhe te seria “Shqipja e drunjtë” e gjuhëtarit Ardian Vehbiu. Termat vijnë nga leksionet dhe librat e ushtrimeve të autorit dhe nga libri i Mishel Fundos “Baza të analizës matematike të sotme”. Burimet i gjeni të plota te [Norma, terminologjia dhe stili](#norma-terminologjia-dhe-stili).

| Gabim | Drejt |
|---|---|
| Le *f* një funksion … | Le të jetë *f* funksion … |
| limitet e mëposhtëm | limitet e mëposhtme |
| numrat reale | numrat realë |
| shembujt e mëposhtme | shembujt e mëposhtëm |
| bashkësi hapura | bashkësi të hapura |
| *f* është e vazhdueshme | *f* është i vazhdueshëm |
| kufiri i bashkësisë së hapur dhe së kufizuar | kufiri i bashkësisë së hapur dhe të kufizuar |
| kufiza e *n* të, shekulli i 20të | kufiza e *n*-të, shekulli i 20-të |

## Përmbajtja

Plugin-i përbëhet nga këto pjesë (*skills*), të cilat Claude i përdor vetë, sa herë që puna e kërkon:

- **shqipja-matematikore** mbledh rregullat e gramatikës, të drejtshkrimit, të stilit dhe të terminologjisë. Vlen për të shkruar, për të përkthyer dhe për të ndrequr tekste. Programi i kontrollit lexon skedarë LaTeX, Word, Markdown dhe tekst të thjeshtë.
- **latex-ne-word** kthen në Word dokumentet e shkruara në LaTeX. Teoremat, ekuacionet, figurat dhe citimet i ruajnë numrat, ndërsa formulat mund të ndryshohen drejtpërdrejt në Word.
- **leksione-beamer** ndihmon për leksione universitare në Beamer, me vërtetime, shembuj dhe ushtrime.

## Instalimi

**Në aplikacionin Claude** (në shfletues, në kompjuter ose në Cowork)

1. Te cilësimet aktivizoni *Code execution*, nëse nuk e keni bërë.
2. Hapni *Customize* → *Plugins*. Në disa llogari kjo meny quhet thjesht *Plugins*.
3. Zgjidhni *Add* → *Add marketplace* → *Add from a repository* dhe shkruani `feleqi/matematika-shqip`.
4. Shtoni plugin-in **matematika-shqip**.

**Në Claude Code**

```
/plugin marketplace add feleqi/matematika-shqip
/plugin install matematika-shqip@matematika-shqip
```

## Përdorimi

Kërkesat shkruhen me fjalë të zakonshme, si në bisedë me kolegët:

> Kontrollo këtë temë diplome: gjuhën, termat dhe saktësinë e pohimeve.

> Përkthe në shqip këtë kapitull. Përdor termat “pabarazi” dhe “indeks”.

> Kthe në Word këtë artikull të shkruar në LaTeX.

> Përgatit në Beamer leksionin për seritë numerike.

## Norma, terminologjia dhe stili

**Norma** përfshin gramatikën dhe drejtshkrimin, dhe shkeljet e saj Claude i ndreq. Për shembull, emrat mashkullorë që e bëjnë shumësin me *-e*, si edhe disa nga ata me *-ra*, në shumës janë të gjinisë femërore: *limitet e mëposhtme*, *funksionet e vazhdueshme* ([Çerpja dhe Çepani, 2021](https://www.dpublication.com/wp-content/uploads/2021/05/29-1029.pdf), në anglisht). Rregullat e drejtshkrimit janë përmbledhur për tekste matematikore te [drejtshkrimi.md](skills/shqipja-matematikore/references/drejtshkrimi.md), me numrat e paragrafëve të [“Drejtshkrimit të gjuhës shqipe”](https://fjalori.online/drejtshkrimi?all=1) (Tiranë, 1973), të hartuar sipas vendimeve të Kongresit të Drejtshkrimit. Fjalët e dyshimta kërkohen te [Fjalori i madh i gjuhës shqipe](https://fjalori.online/) i Akademisë së Shkencave.

**Terminologjia** nuk është kudo e njëjtë: thuhet mosbarazim dhe pabarazi, shtyllë dhe kolonë, tregues dhe indeks. Kur teksti shkruhet nga fillimi, Claude përdor termat që këshillon autori i plugin-it. Nëse në tekst është zgjedhur tashmë varianti tjetër, e ruan dhe kujdeset që variantet të mos përzihen. Termat e analizës, nga hapësirat metrike te integralet, janë mbledhur sipas fushave te [termat.md](skills/shqipja-matematikore/references/termat.md). Pranë tyre jepen edhe termat e Mishel Fundos (“Baza të analizës matematike të sotme”, Shtëpia Botuese e Librit Shkollor, Tiranë, 1987), me numrin e faqes.

**Stili** synon të shmangë “shqipen e drunjtë”: foljet e zbrazëta (“kryejmë njehsimin e integralit” në vend të “njehsojmë integralin”), emrat e tepërt (“fakti që”, “procesi i”), shprehjet si “në mënyrë uniforme” në vend të “uniformisht”. Rregullat mbështeten te seria [Shqipja e drunjtë](https://peizazhe.com/?s=Shqipja+e+drunjte) e gjuhëtarit Ardian Vehbiu te *Peizazhe të fjalës* (2008–2009), ndërsa formulimi dhe shembujt janë të këtij plugin-i. Meqë janë çështje stili, Claude i jep si këshilla, jo si gabime.

Rregullat dhe termat e tjerë i gjeni te [SKILL.md](skills/shqipja-matematikore/SKILL.md).

## Kufizimet

- Programi i kontrollit kap gabimet e shpeshta, por jo të gjitha. Ndonjëherë shënon edhe diçka që nuk është gabim.
- Lista e termave mbulon sidomos analizën dhe algjebrën lineare. Për gjeometrinë, probabilitetin dhe matematikën shkollore është ende e shkurtër.
- Në Word nuk kalojnë citimet me biblatex, `\pageref` dhe teoremat e ndërtuara me tcolorbox. Në fund programi tregon çfarë ka mbetur pa u zgjidhur.
- Claude mund të gabojë edhe në matematikë, prandaj vërtetimet dhe llogaritjet duhen lexuar me kujdes.

## Vërejtje, sugjerime dhe bashkëpunim

Plugin-i është punë në vazhdim. Mirëpriten vërejtje dhe sugjerime: për terma që mungojnë ose për rregulla të diskutueshme shkruani te *Issues*, në krye të faqes. Shënoni termin, fjalinë ku përdoret dhe, mundësisht, librin ose fjalorin ku gjendet.

Mirëpriten edhe kolegë që dëshirojnë t'i bashkohen nismës, për ta bërë së bashku plugin-in gjithnjë e më të plotë e më të dobishëm. Mjafton të shkruajnë te *Issues*.

## Autori dhe licenca

Ermal Feleqi, Universiteti “Ismail Qemali”, Vlorë.

Plugin-i shpërndahet me [licencën MIT](LICENSE): kushdo mund ta përdorë, ta ndryshojë dhe ta shpërndajë lirisht, me kusht që të ruhet shënimi i licencës me emrin e autorit.

## In English

This Claude plugin helps you write texts with mathematical content in standard Albanian, with careful style and consistent terminology. It separates the norm (gender agreement, articles, and the official spelling rules condensed for mathematics) from recommended terminology and respects the terms an author already uses. The rules draw on the official orthography, “Drejtshkrimi i gjuhës shqipe”, and on Ardian Vehbiu's essays on “wooden” Albanian; the terms come from the author's lecture notes and exercise books and from Mishel Fundo's textbook of analysis (Tirana, 1987). The plugin includes a glossary of the terms of analysis, a checking script for LaTeX, Word, Markdown and plain text files, a LaTeX-to-Word converter that keeps numbering, citations, figures and editable formulas, and a method for Beamer lectures. To install it, add this repository as a plugin marketplace with the commands above. Comments and collaborators are welcome: please open an issue.
