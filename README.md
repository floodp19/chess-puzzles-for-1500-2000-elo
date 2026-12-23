# chess-puzzles-for-1500-2000-elo

An interactive chess tactics trainer: 400 puzzles rated 1500 to 1999, half with White to move and half with Black.

## Run it

```
python3 -m http.server 8000
```

Then open http://localhost:8000. It needs a server because the page fetches `puzzles.json`. Progress is saved in the browser's localStorage.

## Files

- `index.html`: the trainer
- `puzzles.json`: the puzzles. `fen` is the position before the opponent's move, which is the first entry in `moves`; `side` is the side you play.
- `chess.js`: chess.js 0.10.3, move rules (licence in `chess.js.LICENSE`)
- `pieces.js`: piece artwork by Colin M.L. Burnett, via python-chess
- `tools/build_puzzles.py`: picks a balanced set from the Lichess database and checks every solution with Stockfish
- `tools/check_puzzles.js`: replays every puzzle to confirm the moves are legal
- `tools/browser_test.js`: solves three puzzles in a browser (needs Playwright and the server above)

## Rebuild the puzzles

Needs Stockfish at `/usr/games/stockfish` and `pip install chess zstandard`. A partial download works.

```
curl -r 0-50000000 -o /tmp/puzzles.csv.zst https://database.lichess.org/lichess_db_puzzle.csv.zst
python3 tools/build_puzzles.py /tmp/puzzles.csv.zst puzzles.json
```

Puzzles and ratings come from the [Lichess open database](https://database.lichess.org/) (CC0).
