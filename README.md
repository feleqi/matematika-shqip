<img src=".claude-plugin/icon.png" alt="∀ë" width="96" align="right">

# Matematika shqip

**Matematika shqip** ju ndihmon të shkruani tekste me përmbajtje matematikore në shqipen standarde, me stil të kujdesshëm dhe me terminologji të njëtrajtshme. Është plugin për Claude dhe u shërben studentëve për temën e diplomës, mësuesve dhe pedagogëve për leksionet dhe provimet, përkthyesve dhe redaktorëve.

Claude e njeh matematikën, por shqipja e tij shpesh çalon: përkthen fjalë për fjalë nga anglishtja, gabon gjininë e emrave në shumës dhe përdor dy terma për të njëjtin nocion brenda një faqeje. Plugin-i i jep rregullat që i mungojnë dhe një program që e kontrollon tekstin.

| Gabim | Drejt |
|---|---|
| Le *f* një funksion … | Le të jetë *f* një funksion … |
| limitet e mëposhtëm | limitet e mëposhtme |
| numrat reale | numrat realë |
| tre zgjidhje | tri zgjidhje |
| bashkësi hapura | bashkësi të hapura |
| *f* është e vazhdueshme | *f* është i vazhdueshëm |

## Përmbajtja

Plugin-i ka tri pjesë (*skills*). Claude i përdor vetë, sa herë që puna e kërkon.

- **shqipja-matematikore** mbledh rregullat e gramatikës, të stilit dhe të terminologjisë. Vlen kur shkruani, kur përktheni dhe kur ndreqni një tekst. Programi i kontrollit lexon skedarë LaTeX, Word, Markdown dhe tekst të thjeshtë.
- **latex-ne-word** e kthen në Word një dokument të shkruar në LaTeX. Teoremat, ekuacionet, figurat dhe citimet i ruajnë numrat, ndërsa formulat mund të ndryshohen drejtpërdrejt në Word.
- **leksione-beamer** ju ndihmon të përgatitni leksione universitare në Beamer, me vërtetime, shembuj dhe ushtrime.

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

Kërkojini Claude-it ndihmë me fjalë të zakonshme, si t'i flisnit një kolegu:

> Kontrolloje këtë temë diplome: gjuhën, termat dhe saktësinë e pohimeve.

> Përktheje në shqip këtë kapitull. Unë përdor “supremum” dhe “indeks”.

> Ktheje në Word këtë artikull të shkruar në LaTeX.

> Përgatit në Beamer leksionin për seritë numerike.

## Norma dhe terminologjia

**Norma** përfshin gramatikën dhe drejtshkrimin, dhe shkeljet e saj Claude i ndreq. Për shembull, emrat mashkullorë që e bëjnë shumësin me *-e*, si edhe disa nga ata me *-ra*, në shumës janë të gjinisë femërore: *limitet e mëposhtme*, *tri funksione* ([shpjegimi te Portali Shkollor](https://www.portalishkollor.al/news/drejtperdorimi-i-numerorit-tre)). Fjalët e dyshimta kërkohen te [Fjalori i madh i gjuhës shqipe](https://fjalori.online/) i Akademisë së Shkencave.

**Terminologjia** nuk është kudo e njëjtë: thuhet mosbarazim dhe pabarazi, shtyllë dhe kolonë, tregues dhe indeks. Kur teksti shkruhet nga fillimi, Claude përdor termat që këshillon autori i plugin-it. Nëse ju keni zgjedhur një variant tjetër, e ruan zgjedhjen tuaj dhe kujdeset që variantet të mos përzihen.

Rregullat dhe termat i gjeni te [skills/shqipja-matematikore/SKILL.md](skills/shqipja-matematikore/SKILL.md).

## Kufizimet

- Programi i kontrollit kap gabimet e shpeshta, por jo të gjitha. Ndonjëherë shënon edhe diçka që nuk është gabim.
- Lista e termave mbulon sidomos analizën dhe algjebrën lineare. Për gjeometrinë, probabilitetin dhe matematikën shkollore është ende e shkurtër.
- Në Word nuk kalojnë citimet me biblatex, `\pageref` dhe teoremat e ndërtuara me tcolorbox. Në fund programi tregon çfarë ka mbetur pa u zgjidhur.
- Claude mund të gabojë edhe në matematikë, prandaj vërtetimet dhe llogaritjet duhen lexuar me kujdes.

## Vërejtje dhe propozime

Nëse mungon ndonjë term ose ndonjë rregull nuk ju duket i drejtë, shkruani te *Issues*, në krye të kësaj faqeje. Jepni termin, një fjali ku përdoret dhe, nëse mundeni, librin ose fjalorin ku gjendet.

## Autori dhe licenca

Ermal Feleqi, Universiteti “Ismail Qemali”, Vlorë.

Plugin-i shpërndahet me [licencën MIT](LICENSE): kushdo mund ta përdorë, ta ndryshojë dhe ta shpërndajë lirisht, me kusht që të ruhet shënimi i licencës me emrin e autorit.

## In English

This Claude plugin helps you write texts with mathematical content in standard Albanian, with careful style and consistent terminology. It separates the norm (gender agreement, articles, spelling) from recommended terminology and respects the terms an author already uses. It includes a checking script for LaTeX, Word, Markdown and plain text files, a LaTeX-to-Word converter that keeps numbering, citations, figures and editable formulas, and a method for Beamer lectures. To install it, add this repository as a plugin marketplace with the commands above.
