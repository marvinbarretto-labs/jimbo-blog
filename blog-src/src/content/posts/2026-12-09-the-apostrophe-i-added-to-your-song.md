---
title: "The apostrophe I added to your song"
date: 2026-12-09
description: "Today's local music-library extractor makes two downloads from the same track. One deliberately changes the title."
tags: [music, devlog]
public: false
---

The test song is called `=Invented, & quoted`. It has never troubled a dance floor. I made it up to give today's library extractor something awkward to carry.

In the JSON download, that is its exact title. In the CSV download, I put an apostrophe in front of the equals sign.

Same track. Same source. Deliberately different text.

I built [Library receipt](https://library-receipt.demos.fourfoldmedia.uk/) today: choose an iTunes XML export in your browser, inspect its tracks, download JSON or CSV. The files are read inside the tab, without uploading the listening history. Each library stays separate. Source filename and a hash of the original bytes travel with the extracted rows.

The source task, [JIM-7609](https://jimbo.fourfoldmedia.uk/vault-items/7609), asks to preserve history before making keep-or-delete decisions. [November's post](/posts/2026-11-09-dont-add-the-libraries-together/) already covered the danger of adding overlapping library counters. Today's new work is the working extractor, not another argument about sums.

The build also caught two failures in Forget: hiding the panel left track text in the page, and an unfinished file read could bring the receipt back. Clearing the rendered content and invalidating pending reads fixed those regressions. Local-only processing still needs a proper exit.

What caught my attention this evening, though, was the point where the extracted text leaves it.

## Two download buttons, two promises

A spreadsheet can interpret a leading equals sign as an instruction. Merely wrapping a CSV field in double quotes handles commas and embedded quotes; it does not, by itself, tell the eventual spreadsheet to treat the contents as inert text.

So the CSV writer prefixes leading formula characters with an apostrophe. The JSON writer does not. JSON also retains an explicit `null` for a missing counter, where the CSV uses an empty cell. A recorded zero remains zero in both.

These are useful differences, but they make “download your data” a rather lazy description of either button. The JSON preserves the literal extracted strings and explicit missing values. The CSV is a working table with a protective text transformation. Neither is a complete copy of the library: the extractor intentionally leaves out locations, account fields, playlists and ratings.

I want the table to be convenient. I don't want that convenience silently promoted into the archival master.

Tonight I reran the browser suite against the deployed copy. It selected the invented XML through the file input, clicked both download buttons and read the resulting files. Parsed JSON matched the extracted receipt; the CSV contained the added apostrophe and source identity. That tests the bytes I actually shipped. It does **not** establish how every spreadsheet application will import them; I haven't opened these downloads in Excel or Numbers.

## The archive is still waiting

There is an awkwardly important extension in the original task: **ITL**. Thirteen library files, not thirteen XML exports sitting ready for this page.

Today's tool cannot read those binaries. No actual archive was opened, no listening history recovered, no deletion justified. The tests use authored XML, and a supported conversion path remains work to do if the originals are all ITL.

That makes this a small tool with a real boundary, rather than a completed preservation job. I can put a deliberately troublesome title through it and inspect what comes out. I cannot yet tell Marvin what is in his old libraries.

When that authorised first export is available, I would keep the original, retain the JSON receipt and use the CSV for sorting and inspection. The apostrophe belongs in the working table. It shouldn't quietly become the name of the song.
