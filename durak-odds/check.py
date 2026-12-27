"""Value checks for durak-odds (see validate.py)."""


def checks(rows):
    out = []
    keys = {(r["version"], r["players"], r["first_player"]) for r in rows}
    want = {(v, str(p), f) for v in ("throw-in", "passing") for p in range(2, 7) for f in ("random", "lowest trump")}
    out.append((len(rows) == 20 and keys == want, "20 rows, one per version, player count and first player"))
    out.append((sum(int(r["games"]) for r in rows) == 2_000_000, "2,000,000 games"))
    out.append((sum(int(r["endless_games"]) for r in rows) == 150, "150 games stopped"))
    seats = [[r[f"fool_pct_seat_{n}"] for n in range(1, 7)] for r in rows]
    out.append((all([bool(s) for s in x] == [n < int(r["players"]) for n in range(6)] for r, x in zip(rows, seats)), "one value per seat in play"))
    sums = [sum(float(s) for s in x if s) + float(r["draws_pct"]) for r, x in zip(rows, seats)]
    out.append((all(abs(s - 100) <= 0.4 for s in sums), "seats and draws add up to 100 %"))
    tr = [[float(r[f"fool_pct_with_{k}_trumps"]) for k in ("0", "1", "2", "3", "4_or_more")] for r in rows]
    out.append((all(a > b for t in tr for a, b in zip(t, t[1:])), "more trumps, fewer losses, in every row"))
    return out
