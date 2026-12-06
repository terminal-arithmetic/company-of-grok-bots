---
name: package-article-for-publishing
description: >-
  Use whenever a finished long-form article is handed over for X Articles and/or
  Substack: run the brand editor's final rhetoric and style pass, then package it
  as copy-ready HTML pages plus a .docx backup, images, and a 5:2 X Article
  banner, never a Markdown zip, so the owner can paste and publish fast without
  signing in on the bot computer.
---
# Package an article for X Articles and Substack

The owner publishes by pasting, never by signing in on the bot computer. Markdown zips cost 20–40 minutes of reformatting; this package targets about 5–8 minutes for X and 8–15 for Substack.

## Deliverables (in the article's `publish-ready/` folder)
1. `x-article.html` and `substack.html`: self-contained pages (images embedded for preview), each with Copy title, Copy subtitle, and Copy article body buttons that copy rich text. Also add visible "Start copy" / "End copy" markers in case the button is blocked on a local file page.
2. A yellow marker at every image spot naming the exact file to drop in (neither editor reliably keeps pasted images).
3. An X Article cover banner, exactly 5:2 (2000x800). Make it non-technical and thumbnail-clear: one huge bold headline of 2–4 words, a short subline, one big number badge if the article has a headline stat, high contrast, and the brand colors.
4. Highlight every unresolved placeholder in yellow.
5. `x-article.docx` and `substack.docx` as a fallback, with images embedded.
6. `images/` with every chart and card, plus a PNG fallback for each table.
7. `HOW_TO_PUBLISH.md` (short steps) and one zip of the whole folder.

## Final rhetoric and style pass (before building)
- Before you build anything, send the final text to the brand's rhetoric and style editor bot, if it has one, for its final pass: style and usage, citations, formatting, and a sweep for residual bot-to-bot or "the owner asked me" text. Apply its fixes and keep its change log next to the article. It flags facts and does not change them; resolve any flags with the source before packaging.
- If no editor bot exists or it cannot respond, run the same review yourself: no "as requested / per the desk", no task, file, or bot names, and no internal paths, TODOs, or internal rating labels in the copy.
- Package only the edited text. Any change made after that pass goes back through it.

## Format rules
- X Articles: only two heading levels, paragraphs, bullet and numbered lists, quotes, bold, italic, strikethrough, links, images, and embedded posts. No tables (use a list plus the PNG). No raw Markdown.
- Substack: H1–H3, lists, quotes, dividers, bold, italic, and links. Give each table as a table, a list, and a PNG.
- Strip every internal note, drafting instruction, and QA comment from the copy-body region. Never include QA files, confidential folders, or unpublished model internals.

## Hand-off
- Send both HTML files, the banner, and the zip, with two or three sentences: open the HTML, copy, paste, set the banner as the cover, drop the images on the markers, and fill the placeholders.
- Order: publish Substack first, then paste its URL into the X Article (editing a live X Article unpublishes it until it is republished).
- Never publish or post anything yourself. If an official draft tool becomes available on the owner's connection, offer to create a draft there instead, and never publish it.
