---
name: latex-ne-word
description: "Use when a LaTeX document (thesis, article, lecture notes, exercise list) must also be delivered as Word (.docx), or when a .docx made from LaTeX has lost its numbering, letters, formulas, citations or figures."
---

# LaTeX to Word without losing the numbering

Plain `pandoc file.tex -o file.docx` loses things silently: equation numbers, citations, TikZ drawings, figure and table numbers, the letters of sub-exercises, and lists that continue from one section to the next. Use the script `scripts/tex2docx.py`, in the folder of this file.

1. Finish the corrections in the .tex first, so that the PDF and the Word file are rebuilt once.
2. Work on a copy outside the user's folder, with every file the document needs (\input files, figures, .bbl). Run pdflatex until the references are resolved, usually twice: the script reads the numbers from the .aux file.
3. Run it:

   ```
   python3 scripts/tex2docx.py file.tex file.docx
   ```

   It keeps the numbers of sections, theorems, equations with a \label, figures, tables and citations, keeps the letters and numbers of lists, and turns PDF figures and TikZ drawings into pictures. Formulas become Word formulas that can be edited.
4. Read its report. Whatever stands under "Për t'u parë" (to be looked at) did not come through: fix it in the copy and run it again, or tell the user.
5. Compare with the PDF: the same sections, theorem numbers, last exercise number and letters. Not supported: \pageref, biblatex, list labels with words such as "Ushtrimi 1", theorems made with tcolorbox, Beamer. LibreOffice without its Math module shows formulas as blanks; that is the viewer, not the file.
6. If the user's .docx was changed after it was last delivered, somebody has edited it in Word: ask before replacing it.
7. Replace the .tex, the PDF and the Word file together, so that they match. Say that the Word file was checked by script and should be opened once in Word. A table of contents fills in when Word asks to update the fields.
