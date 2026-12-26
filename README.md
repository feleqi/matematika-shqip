<img src=".claude-plugin/icon.png" alt="∀ë" width="96" align="right">

# Matematika shqip

Plugin për Claude që e ndihmon të shkruajë matematikë në shqip të saktë dhe të njëtrajtshme. U vjen në ndihmë studentëve që shkruajnë temën e diplomës, mësuesve, pedagogëve, përkthyesve dhe kujtdo tjetër që shkruan shqip tekste me përmbajtje matematikore.

Pa udhëzime, Claude shpesh përkthen fjalë për fjalë nga anglishtja, gabon gjininë në shumës dhe përdor dy terma për të njëjtin nocion brenda një faqeje. Plugin-i i jep rregullat që i mungojnë dhe një skript që e kontrollon tekstin.

| Shkruhet shpesh | Shkruhet drejt |
|---|---|
| Le *f* një funksion … | Le të jetë *f* një funksion … |
| limitet e mëposhtëm | limitet e mëposhtme |
| numrat reale | numrat realë |
| tre zgjidhje | tri zgjidhje |
| bashkësi hapura | bashkësi të hapura |
| *f* është e vazhdueshme | *f* është i vazhdueshëm |

## Çfarë përmban

Tri skill-e, që Claude i përdor vetë kur puna e kërkon:

- **shqipja-matematikore**: gramatika, termat dhe mënyra e formulimit, kur shkruani, përktheni ose kontrolloni një tekst. Skripti i kontrollit lexon skedarë LaTeX, Word, Markdown dhe tekst të thjeshtë.
- **latex-ne-word**: e kthen një dokument LaTeX në Word. Ruan numrat e teoremave, të ekuacioneve, të figurave dhe të citimeve, shkronjat e nënpikave dhe formulat, të cilat në Word mund të ndryshohen.
- **leksione-beamer**: një metodë për leksione universitare në Beamer, me vërtetime, shembuj dhe ushtrime.

## Instalimi

**Në aplikacionin Claude** (në shfletues, në kompjuter ose në Cowork)

1. Te cilësimet duhet të jetë i aktivizuar *Code execution*.
2. Hapni *Customize* → *Plugins*. Në disa llogari menyja quhet drejtpërdrejt *Plugins*.
3. Klikoni *Add* → *Add marketplace* → *Add from a repository* dhe shkruani `feleqi/matematika-shqip`.
4. Shtoni plugin-in **matematika-shqip**.

**Në Claude Code**

```
/plugin marketplace add feleqi/matematika-shqip
/plugin install matematika-shqip@matematika-shqip
```

## Si përdoret

Kërkojini Claude-it punën në shqip, siç do t'ia kërkonit një kolegu:

> Kontrolloje këtë temë diplome: gjuhën, termat dhe pohimet matematikore.

> Përktheje këtë kapitull në shqip. Unë përdor “supremum” dhe “indeks”.

> Ktheje këtë artikull LaTeX në Word, me të gjithë numrat.

> Bëj leksionin për seritë numerike në Beamer.

## Norma dhe termat

Plugin-i i mban veç dy gjëra.

**Norma** ka të bëjë me gramatikën dhe drejtshkrimin, dhe shkeljet e saj Claude i ndreq. Për shembull, emrat mashkullorë me shumës në *-e* dhe një pjesë e atyre në *-ra* marrin në shumës gjininë femërore: *limitet e mëposhtme*, *tri funksione* ([shpjegimi te Portali Shkollor](https://www.portalishkollor.al/news/drejtperdorimi-i-numerorit-tre)).

**Termat** kanë shpesh më shumë se një variant në përdorim: mosbarazim dhe pabarazi, shtyllë dhe kolonë, tregues dhe indeks. Kur shkruan nga fillimi, Claude përdor termat që ka zgjedhur autori i plugin-it. Nëse ju përdorni variantin tjetër, e ruan dhe kujdeset vetëm që të mos përzihen.

Rregullat dhe termat gjenden te [skills/shqipja-matematikore/SKILL.md](skills/shqipja-matematikore/SKILL.md).

## Kufizime

- Skripti i kontrollit kap gabimet e shpeshta, jo të gjitha, dhe disa nga gjetjet e tij janë alarme të rreme.
- Lista e termave mbulon sidomos analizën dhe algjebrën lineare. Për gjeometrinë, probabilitetin dhe matematikën shkollore është ende e shkurtër.
- Në Word nuk kalojnë citimet me biblatex, `\pageref` dhe teoremat e ndërtuara me tcolorbox. Skripti tregon në fund çfarë ka mbetur pa u zgjidhur.
- Claude mund të gabojë edhe në matematikë, prandaj vërtetimet dhe llogaritjet duhen lexuar.

## Vërejtje dhe propozime

Nëse mungon një term ose një rregull është i gabuar, hapni një *issue* në GitHub. Shkruani termin, një fjali ku përdoret dhe, nëse mundeni, librin ose fjalorin ku gjendet.

## Autori dhe licenca

Ermal Feleqi, Universiteti “Ismail Qemali”, Vlorë.

Licenca është [MIT](LICENSE): plugin-i mund të përdoret, të ndryshohet dhe të shpërndahet lirisht, me kusht që të ruhet shënimi i licencës me emrin e autorit.

## In English

A Claude plugin for writing, translating and checking mathematics in Albanian. It separates the norm (gender agreement, articles, spelling) from recommended terminology and respects the terms an author already uses. It includes a checking script for LaTeX, Word, Markdown and plain text files, a LaTeX-to-Word converter that keeps numbering, citations, figures and editable formulas, and a method for Beamer lectures. To install it, add this repository as a plugin marketplace with the commands above.
