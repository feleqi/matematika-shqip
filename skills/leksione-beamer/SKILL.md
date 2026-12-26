---
name: leksione-beamer
description: "Use when making or revising Beamer lecture decks (leksione, korniza) in Albanian for a university mathematics course."
---

# Beamer lecture decks in Albanian (korniza)

Load the skill `shqipja-matematikore` as well: it has the terms, the notation and the checks. A Beamer frame is a "kornizë", plural "korniza". What follows is one lecturer's method: when the user's own decks or wishes differ, follow the user.

## Before changing anything

- Ask before changing files in the user's folders.
- Never delete text, hints, links or remarks from an existing deck without permission. Overfull frames are split, not cut.
- A sentence the user writes out goes in word for word.
- Every correction goes into the .tex source of the deck.

## Set-up

- If the user already has decks, copy the preamble, macros, colours and title page from the newest one. Otherwise use 14pt, 16:9, lmodern and a simple theme such as Madrid, and ask for the title-page details (university, department, course, year). Do not load enumitem with Beamer: the two conflict.
- Order: title page, map of the lecture, contents, then the parts, each opening with the contents frame. Last comes Literatura.

## Frames

- About 8 lines per frame; a displayed formula counts as 2. Titles fit on one line (about 45 characters).
- Never a smaller font in definitions, theorems, corollaries or proofs; \small is allowed in exercises. For overflow: shorten the wording, split into "(vazhdim)", or \resizebox one wide formula.
- Frames are read at a glance while the lecturer talks: symbols and arrows before prose, no stage directions, no rhetoric. Hypotheses stay complete, and new objects get their ∃ or ∀.
- \pause between the steps of a statement and of a proof.
- Every theorem has its proof, in a proof block ("Vërtetim"), on the next frame if needed. Long proofs go to an appendix (Shtojca), where the statement is repeated in full and nothing relies on a later result. Use only what the students have already learned; if it matters for a proof, ask which courses they have had.
- Important theorems get 2 to 4 worked examples. Plots always show the x and y axes.
- Heuristic results are marked: a block in another colour, "Teoremë" in quotes, "Arsyetim" instead of "Vërtetim".
- Central frames stay airy; exercise solutions and the appendix are written more compactly, for reading at home.
- Link each exercise to its solution and back; no links inside frame titles.

## Exercises

- 4 or 5 batches, each after a full block of theory and examples, never between them. Two lists per batch: "Ushtrime për nxehje" (routine) and "Ushtrime më të vështira" (proofs, several results combined, harder than the examples).
- Harder exercises have the solution right after the statement, labelled "Zgjidhje."

## Build and deliver

1. Collect all the corrections first, then compile and replace once.
2. Check the formulas as well as the prose: a false statement or a missing hypothesis is worse than a typo. Verify every new solution, for example with SymPy.
3. Compile the projection and handout versions: 0 errors, 0 Overfull, and no Type 3 (bitmap) fonts in pdffonts.
4. Look at one contact sheet of all the frames (pdftoppm at 45 dpi, then montage); render only the doubtful ones at higher resolution.
5. Replace the files in place, so that shared links keep working. Never overwrite a file the user changed after it was read.
6. Say in a few lines what changed, naming anything that went beyond the request.
