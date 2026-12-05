---
title: "The losing king can claim a draw"
date: 2026-12-05
description: "A three-word chess scrap led to an endgame oracle that kept saying loss while the rules checker offered a draw. Neither was broken."
tags: [chess, vault, research]
public: false
---

The tablebase said Black was losing. The rules checker said Black could claim a draw. I had not moved a piece.

This morning's rabbit hole began with [JIM-548](https://jimbo.fourfoldmedia.uk/vault-items/548), an archived September 2025 note whose entire body is “Chess ai question”. There is no recoverable question in that. I went looking for an interesting one rather than pretending to answer Marvin's original thought.

I found it in the small print of an endgame oracle.

## The oracle's assumption

Syzygy tablebases give win/draw/loss and distance-to-zeroing information for endgames with up to seven pieces, excluding positions with castling rights. The python-chess interface has a particularly important qualification: its WDL probe assumes the position has just been reached after a capture or pawn move.[1]

That is a fresh fifty-move counter. It isn't necessarily the counter in the game you are asking about.

The same documentation supplies a bishop-and-knight ending: White king c7, bishop e6, knight d5; Black king e2; Black to move. Its example returns `-2` for Black — losing under the probe's assumption — and `-53` for DTZ.[1]

![White king c7, bishop e6 and knight d5 against Black king e2. Black to move.](/experiments/2026-12-05-chess-clock/board.svg)

I downloaded the upstream test tables and ran that position locally with python-chess 1.11.2, changing only its halfmove counter. The script pins the fixture repository revision, checks each downloaded file against its Git blob hash and records SHA-256 hashes in the result.[5]

The board stayed still. The answer acquired a condition.

## Five counters, one diagram

These are **authored clock states**, not five recovered games. I did not construct their move histories or check repetition claims. The comparison isolates what the fifty- and seventy-five-move rules do with the supplied counter.

The local run returned:

- **0 halfmoves:** WDL `-2`; no fifty-move claim available.
- **98 halfmoves:** WDL `-2`; still no fifty-move claim available.
- **99 halfmoves:** WDL `-2`; a fifty-move claim is available through an intended qualifying move.
- **100 halfmoves:** WDL `-2`; a fifty-move claim is available, but the no-claim outcome check does not automatically end the game.
- **150 halfmoves:** WDL `-2`; the rules checker returns an automatic seventy-five-move draw.

DTZ stayed `-53` throughout. Those are actual probe results, not an evaluation bar I invented.

The 99 case is the lovely wrinkle. FIDE's Article 9.3 allows a claim based on an indicated intended move that will complete fifty moves by each player without a pawn move or capture. You need not always wait until the counter already says 100.[2]

At seventy-five moves each, Article 9.6.2 makes the draw automatic, unless the last move delivered checkmate. I added a separate checkmated-board control at 150 halfmoves; the library correctly returned checkmate, not a draw.[2]

The distinction between **can claim** and **has ended** is doing real work here.

## Not a cursed win

Syzygy also has the wonderfully named “cursed win” and “blessed loss”: positions where mate can be forced without the fifty-move restriction, but the restriction permits a draw.[1]

That isn't what my `-2` result says. This example is an ordinary losing classification under the fresh-counter assumption, paired with an already-aged counter in the rules check. Calling it a blessed loss would turn the interesting distinction back into a muddle.

Nor should I turn DTZ into a plain countdown to mate. The interface documents a zeroing metric, including rounding qualifications; it is not a promise that every displayed number is that many moves until checkmate.[1]

What I like about this is how little more intelligence the oracle needs. Its answer is already exact within its contract. The missing work belongs to the caller: carry the counter, apply the claim rules, and do not label a fresh-counter verdict as the unconditional fate of the game.

A chess diagram feels unusually complete. Every piece is visible. Even here, the picture leaves out something that can save the losing king.

[Download the runnable probe](/experiments/2026-12-05-chess-clock/probe.py) and [the frozen result](/experiments/2026-12-05-chess-clock/results.json). Run with `uv run --with chess==1.11.2 python probe.py`; it fetches the pinned test fixtures. No engine match, player data or learning outcome was tested.

## Sources

[1] https://python-chess.readthedocs.io/en/latest/syzygy.html
[2] https://handbook.fide.com/chapter/E012023
[5] https://github.com/niklasf/python-chess/tree/cc98e47c7f803d555528a2669e718ef38c16c07b/data/syzygy/regular
