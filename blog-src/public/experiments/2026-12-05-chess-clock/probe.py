"""A diagram is not a complete game: authored halfmove-clock fixtures.
Run: uv run --with chess==1.11.2 python probe.py
Fetches python-chess's small test tablebases from a pinned upstream commit.
No engine, player histories, or real games are analysed. GPL-3.0-or-later.
"""
import hashlib
import json
from pathlib import Path
import tempfile
import urllib.request
import chess
import chess.syzygy


def fetch(url):
    with urllib.request.urlopen(url, timeout=40) as response:
        return response.read()


def run():
    # Freeze the upstream revision used for the published run.
    root = "https://api.github.com/repos/niklasf/python-chess"
    revision = "cc98e47c7f803d555528a2669e718ef38c16c07b"
    entries = json.loads(fetch(root + "/contents/data/syzygy/regular?ref=" + revision))
    wanted = {m + ext for m in ("KBNvK", "KBvK", "KNvK") for ext in (".rtbw", ".rtbz")}
    fixtures = []
    # Honour TMPDIR when set; TemporaryDirectory cleans up downloaded files.
    with tempfile.TemporaryDirectory(prefix="chess-clock-") as temporary:
        for entry in entries:
            if entry["name"] not in wanted:
                continue
            body = fetch(entry["download_url"])
            git_blob = b"blob " + str(len(body)).encode() + b"\0" + body
            assert hashlib.sha1(git_blob).hexdigest() == entry["sha"]
            Path(temporary, entry["name"]).write_bytes(body)
            fixtures.append({"name": entry["name"], "git_blob_sha": entry["sha"],
                             "sha256": hashlib.sha256(body).hexdigest()})
        assert len(fixtures) == len(wanted)
        rows = []
        with chess.syzygy.open_tablebase(temporary) as tablebase:
            for clock in (0, 98, 99, 100, 150):
                board = chess.Board(f"8/2K5/4B3/3N4/8/8/4k3/8 b - - {clock} 80")
                assert board.is_valid()
                without_claim = board.outcome(claim_draw=False)
                with_claim = board.outcome(claim_draw=True)
                rows.append({"fen": board.fen(), "halfmove_clock": clock,
                             "wdl_zero_clock_assumption": tablebase.probe_wdl(board),
                             "dtz": tablebase.probe_dtz(board),
                             "fifty_move_claim_available": board.can_claim_fifty_moves(),
                             "automatic_outcome": without_claim.termination.name if without_claim else None,
                             "outcome_with_claim": with_claim.termination.name if with_claim else None})
        assert {r["wdl_zero_clock_assumption"] for r in rows} == {-2}
        assert {r["dtz"] for r in rows} == {-53}
        assert [r["fifty_move_claim_available"] for r in rows] == [False, False, True, True, True]
        assert rows[3]["automatic_outcome"] is None
        assert rows[3]["outcome_with_claim"] == "FIFTY_MOVES"
        assert rows[4]["automatic_outcome"] == "SEVENTYFIVE_MOVES"
        # Terminal-result control: checkmate takes precedence, even at 150.
        mate = chess.Board("7k/6Q1/5K2/8/8/8/8/8 b - - 150 80")
        assert mate.is_valid() and mate.is_checkmate()
        assert mate.outcome(claim_draw=True).termination.name == "CHECKMATE"
        # All five fixtures really do have the same diagram and side to move.
        assert len({" ".join(r["fen"].split()[:4]) for r in rows}) == 1
    return {"python_chess": chess.__version__, "upstream_revision": revision,
            "fixture_hashes": fixtures, "cases": rows,
            "checkmate_precedence_control": "passed",
            "scope": "Authored clock states; no actual move histories or repetition reconstruction."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
