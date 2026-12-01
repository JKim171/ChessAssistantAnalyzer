# Chess Opening Analyzer

Find the openings that win you games, and the ones that lose them.

Enter a Chess.com or Lichess username, or upload a PGN file. The analyzer groups your games by their first N moves and ranks each line by **net wins** (wins minus losses). Lines you play often and lose sit at the top of the "weakest" list. Click any line to replay it on the board, open your recent games with it, or download those games as a PGN.

### Exploring past the opening

The board is interactive: drag a piece or click it and then a highlighted square to try any move, and the engine follows along. **What happens next** lists the moves played from the current position in your own games, with your score after each one and the engine's evaluation. Click one to play it, or use the keyboard: **↑/↓** choose a move, **→** plays it, **←** steps back. The right arrow keeps following moves you've already played, so stepping back and forward retraces your path. This shows where a line that looks fine turns bad, for example a reply you score badly against. **Back to line** returns to the opening.

**Underperforming openings** lists lines where the engine rates your position well after the opening but your score is at least 10% below what that evaluation predicts. That usually means the problem comes later in the game.

### Engine analysis

The board has an evaluation bar, a best-move arrow and the engine's top 3 lines. The analyzer also reviews every move you made in a line and marks inaccuracies (`?!`), mistakes (`?`) and blunders (`??`), each with the better move. The weakest-openings list shows where each line first goes wrong.

Evaluations come from Lichess's public cloud database when it has the position, which covers most common openings and is instant. Otherwise Stockfish 17.1 (lite, about a 7 MB download the first time) runs in your browser at depth 16. Only the board position is sent to Lichess, never your games or username. You can switch the engine off with the checkbox under the board.

## Web app (recommended)

Everything is in one file, `docs/index.html`, and runs in your browser. There's nothing to install.

- **Locally:** double-click `docs/index.html`, or run `python3 -m http.server -d docs` and open http://localhost:8000.
- **Online:** turn on GitHub Pages for this repo (Settings → Pages → Branch: `main`, folder: `/docs`). The app will be at `https://<your-github-username>.github.io/ChessAssistantAnalyzer/`.
- **Shareable link:** add `?user=NAME&site=chesscom` (or `site=lichess`) to the URL and the games load automatically.

## Downloading all your games as PGN

**Easiest:** in the web app, fetch your games and click **Download all games (.pgn)**.

**Command line:** uses only the Python standard library.

```bash
python3 download_games.py YourUsername                  # all Chess.com games
python3 download_games.py YourUsername --months 12      # last 12 months only
python3 download_games.py YourUsername --site lichess   # Lichess
```

**By hand:**
- *Chess.com:* go to `https://www.chess.com/games/archive/YourUsername`, tick the checkbox at the top of the list, and click the download icon. This only gets one page (50 games) at a time, which is why the options above are easier. You can also open `https://api.chess.com/pub/player/yourusername/games/YYYY/MM/pgn` to get a whole month.
- *Lichess:* open `https://lichess.org/api/games/user/YourUsername` in your browser, or use Profile → Export games.

## Original desktop app

`main.py` is the original Tkinter app. It now also runs on macOS and Linux.

```bash
pip install -r requirements.txt
python3 main.py
```

It expects a PGN that contains only games where you played the selected color.
