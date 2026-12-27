"""Value checks for no-ads-game-search (see validate.py)."""
import re


def _share(rows, store, country):
    apps = {r["app_id"]: r["has_ads"] for r in rows if (r["store"], r["country"]) == (store, country)}
    return len(apps), sum(v == "yes" for v in apps.values())


def checks(rows):
    out, yn = [], ("yes", "no")
    ios = lambda r: r["store"] == "App Store"
    out.append((len(rows) == 903 and len({(r["store"], r["country"], r["search"]) for r in rows}) == 33, "903 results of 33 searches"))
    out.append((all(r["has_ads"] in yn and r["in_app_purchases"] in yn and (r["collects_ad_data"] in yn) == ios(r) for r in rows), "yes/no columns hold only yes and no"))
    out.append((all(bool(r["ratings"]) == ios(r) and re.fullmatch(r"\d{4}-\d\d-\d\d", r["checked"]) for r in rows), "ratings only for the App Store, ISO dates"))
    out.append((sum(r["price"] == "" for r in rows) == 1 and all((r["price"] == "") == (r["currency"] == "") for r in rows), "one price missing, currency wherever there is a price"))
    seen = {}
    for r in rows:
        seen.setdefault((r["store"], r["country"], r["app_id"]), set()).add((r["has_ads"], r["in_app_purchases"], r["price"]))
    out.append((all(len(v) == 1 for v in seen.values()), "an app has the same values in every search"))
    for (store, country), want in {("Google Play", "US"): (315, 241), ("Google Play", "DE"): (235, 180), ("App Store", "US"): (247, 159)}.items():
        got = _share(rows, store, country)
        out.append((got == want, f"{store} {country}: {got[1]} of {got[0]} apps marked as having ads, as in the README"))
    return out
