#!/usr/bin/env python3
"""Download all of a player's games into a single PGN file.

Uses only the Python standard library, so there is nothing to install.

Examples:
    python3 download_games.py Crystalizer17
    python3 download_games.py Crystalizer17 --months 12
    python3 download_games.py some_lichess_name --site lichess -o games.pgn
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HEADERS = {"User-Agent": "ChessOpeningAnalyzer/2.0 (python urllib)"}


def get(url, accept=None):
    headers = dict(HEADERS)
    if accept:
        headers["Accept"] = accept
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:  # rate limited: back off and retry
                time.sleep(5 * (attempt + 1))
                continue
            raise


def chesscom(user, months):
    try:
        archives = json.loads(get(f"https://api.chess.com/pub/player/{user.lower()}/games/archives"))["archives"]
    except urllib.error.HTTPError as e:
        sys.exit(f"Chess.com player '{user}' not found." if e.code == 404 else f"Chess.com error: {e}")
    if months:
        archives = archives[-months:]
    games = []
    for i, url in enumerate(archives, 1):
        print(f"  month {i}/{len(archives)}  {url.rsplit('/games/', 1)[1]}", file=sys.stderr)
        pgn = get(url + "/pgn").strip()
        if pgn:
            games.append(pgn)
    return "\n\n".join(games) + "\n"


def lichess(user, months):
    params = {"clocks": "false", "evals": "false", "opening": "true"}
    if months:
        params["since"] = str(int((time.time() - months * 30.44 * 86400) * 1000))
    url = f"https://lichess.org/api/games/user/{urllib.parse.quote(user)}?{urllib.parse.urlencode(params)}"
    print("  streaming from Lichess (about 20 games per second)...", file=sys.stderr)
    try:
        return get(url, accept="application/x-chess-pgn")
    except urllib.error.HTTPError as e:
        sys.exit(f"Lichess player '{user}' not found." if e.code == 404 else f"Lichess error: {e}")


def main():
    p = argparse.ArgumentParser(description="Download all your games as one PGN file.")
    p.add_argument("username")
    p.add_argument("--site", choices=["chesscom", "lichess"], default="chesscom")
    p.add_argument("--months", type=int, default=0, help="only the last N months (default: all time)")
    p.add_argument("-o", "--output", help="output file (default: <username>-<site>.pgn)")
    args = p.parse_args()

    print(f"Downloading {args.username}'s games from {args.site}...", file=sys.stderr)
    pgn = (chesscom if args.site == "chesscom" else lichess)(args.username, args.months)
    out = args.output or f"{args.username}-{args.site}.pgn"
    with open(out, "w", encoding="utf-8") as f:
        f.write(pgn)
    print(f"Saved {pgn.count('[Event ')} games to {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
