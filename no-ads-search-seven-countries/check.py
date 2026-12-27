"""Value checks for no-ads-search-seven-countries (see validate.py)."""
import re


def checks(rows):
    out, yn = [], ("yes", "no")
    out.append((len(rows) == 3203 and len({(r["country"], r["search"]) for r in rows}) == 110, "3,203 results of 110 searches that found something"))
    unread = {r["app_id"] for r in rows if r["has_ads"] == ""}
    out.append((unread == {"com.aquila12.motmelesdirect"}, "one app without a readable page"))
    out.append((all(r["no_ads_words"] in yn and (r["app_id"] in unread or (r["has_ads"] in yn and r["in_app_purchases"] in yn)) for r in rows), "yes/no columns hold only yes and no"))
    out.append((all(re.fullmatch(r"\d{4}-\d\d-\d\d", r["checked"]) for r in rows), "ISO dates"))
    apps = {}
    for r in rows:
        apps.setdefault(r["app_id"], set()).add((r["has_ads"], r["in_app_purchases"]))
    out.append((len(apps) == 779 and all(len(v) == 1 for v in apps.values()), "779 apps, each with the same labels in every search"))
    out.append((sum(v == {("yes", "yes")} or v == {("yes", "no")} for v in apps.values()) == 576, "576 apps marked as having ads"))
    both = [r for r in rows if r["has_ads"] and not (r["country"] == "DE" and r["genre"] in ("word search", "water sort"))]
    for words, first, want in (("no", False, (1189, 1576)), ("yes", False, (1227, 1566)), ("no", True, (52, 54)), ("yes", True, (37, 54))):
        x = [r for r in both if r["no_ads_words"] == words and (not first or r["position"] == "1")]
        got = (sum(r["has_ads"] == "yes" for r in x), len(x))
        out.append((got == want, f"{'first results' if first else 'all results'}, no-ads words {words}: {got[0]} of {got[1]} marked"))
    return out
