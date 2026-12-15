#!/usr/bin/env python3
"""Writes the public-holidays-rest-rules dataset:

  data/public-holidays-rest-rules.csv   main table, one row per country or UK region: the minimum daily rest between
                                        working days with the statute, where the holidays come from, and the 2027 list
  data/public-holidays.csv              one row per public holiday: UK 2019–2028, the other countries 2026–2028
  data/public-holidays-rest-rules.json  {"rows": the main table, "holidays": the second table, ...}

Read-only sources:
  - ShiftWise (shift-calendar-app), by git show: lib/feature/bank_holidays_data.dart (the UK dates, copied by the app
    from gov.uk) and test/bank_holidays_test.dart (the app's pinned 2026 dates of every other country);
  - sources/gov-uk-bank-holidays.json: https://www.gov.uk/bank-holidays.json as fetched on 2026-11-26 (Open Government
    Licence v3.0), for the names and "Substitute day" notes. Its dates must equal the app's, or this script stops.
The other countries' dates are computed here from the national rules the app uses (docs/SOURCES.md in the app),
and 2026 must come out exactly as the app's tests pin it. The rest rules were read on the official sites on 2026-11-26.
Run with this folder as the working directory. Standard library only.
"""
import csv
import json
import os
import re
import subprocess
from datetime import date, timedelta

APP = os.path.expanduser("~/Desktop/mobile_sub_app/shift-calendar-app")
APP_REF = "b3a7536"  # main on 2026-11-26
DS = "public-holidays-rest-rules"
VERSION = "1.0.0"
PAGE = "https://zhukovskyi.space/calculators/shifts/public-holidays-and-rest.html"
UK_YEARS = range(2019, 2029)
YEARS = range(2026, 2029)
LIST_YEAR = 2027
READ = "2026-11-26"

COLUMNS = ["region", "country_code", "region_name", "min_daily_rest_hours", "rest_rule", "rest_law", "rest_law_url",
           "holidays_scope", "holidays_source_url", "holiday_years", "holidays_in_2027", "holidays_2027"]
HOLIDAY_COLUMNS = ["region", "country_code", "date", "weekday", "name", "note"]

GB_WTR = ("Working Time Regulations 1998, regulation 10(1)", "https://www.legislation.gov.uk/uksi/1998/1833/regulation/10")
GB_RULE = "At least 11 consecutive hours of rest in each 24-hour period (workers 18 and over; 12 hours for young workers)."
GOVUK = "https://www.gov.uk/bank-holidays"
# region: (ISO 3166-1 code, name, rest hours or None, rest rule, statute, statute URL, holiday scope, holiday source URL)
REGIONS = {
    "england-and-wales": ("GB", "England and Wales", 11, GB_RULE, *GB_WTR,
                          "Bank holidays, gov.uk list (one-off holidays included)", GOVUK),
    "scotland": ("GB", "Scotland", 11, GB_RULE, *GB_WTR, "Bank holidays, gov.uk list (one-off holidays included)", GOVUK),
    "northern-ireland": ("GB", "Northern Ireland", 11, GB_RULE, "Working Time Regulations (Northern Ireland) 2016, regulation 12(1)",
                         "https://www.legislation.gov.uk/nisr/2016/49/regulation/12",
                         "Bank holidays, gov.uk list (one-off holidays included)", GOVUK),
    "ireland": ("IE", "Ireland", 11, "At least 11 consecutive hours of rest in each period of 24 hours.",
                "Organisation of Working Time Act 1997, section 11",
                "https://revisedacts.lawreform.ie/eli/1997/act/20/section/11/revised/en/html",
                "Public holidays (Citizens Information); a holiday on a weekend stays on its date and gives an entitlement instead",
                "https://www.citizensinformation.ie/en/employment/employment-rights-and-conditions/leave-and-holidays/public-holidays/"),
    "germany": ("DE", "Germany", 11, "At least 11 uninterrupted hours after the end of the daily working time; up to 1 hour less in the sectors listed in § 5(2) (hospitals and care, hotels and restaurants, transport, broadcasting, farming) if each cut is made up within a calendar month or four weeks by a rest of at least 12 hours.",
                "Arbeitszeitgesetz (ArbZG), § 5(1)", "https://www.gesetze-im-internet.de/arbzg/__5.html",
                "The nine holidays common to all 16 states' holiday laws (states add their own)", ""),
    "spain": ("ES", "Spain", 12, "At least 12 hours between the end of one working day and the start of the next.",
              "Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015), article 34.3",
              "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430",
              "The ten national days (Estatuto de los Trabajadores art. 37.2); regions can swap some of them",
              "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430"),
    "france": ("FR", "France", 11, "At least 11 consecutive hours of daily rest; exceptions in L3131-2 and L3131-3.",
               "Code du travail, article L3131-1", "https://code.travail.gouv.fr/code-du-travail/l3131-1",
               "Code du travail, article L3133-1 (Alsace-Moselle adds Good Friday and 26 December)",
               "https://code.travail.gouv.fr/code-du-travail/l3133-1"),
    "italy": ("IT", "Italy", 11, "11 hours of consecutive rest every 24 hours.",
              "Decreto legislativo 8 aprile 2003, n. 66, article 7",
              "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-08;66~art7",
              "Law 260/1949 as amended and Law 151/2025 (4 October from 2026); local patron saints not included",
              "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1949-05-27;260"),
    "netherlands": ("NL", "Netherlands", 11, "At least 11 uninterrupted hours in every 24 hours (workers 18 and over), once in every 7 × 24 hours reducible to 8 if the work requires it.",
                    "Arbeidstijdenwet, article 5:3(2)",
                    "https://wetten.overheid.nl/jci1.3:c:BWBR0007671&hoofdstuk=5&paragraaf=5.2&artikel=5:3",
                    "Official holidays (Rijksoverheid); whether one is a paid day off depends on the collective agreement",
                    "https://www.rijksoverheid.nl/onderwerpen/arbeidsovereenkomst-en-cao/vraag-en-antwoord/officiele-feestdagen"),
    "poland": ("PL", "Poland", 11, "At least 11 hours of uninterrupted rest in every 24 hours (with the exceptions of § 3 and arts. 136 § 2 and 137).",
               "Kodeks pracy, art. 132 § 1 (consolidated text, Dz. U. 2026 poz. 1245)",
               "https://api.sejm.gov.pl/eli/acts/DU/2026/1245/text.pdf",
               "Ustawa o dniach wolnych od pracy (1951) as amended; Christmas Eve a day off from 2025",
               "https://www.gov.pl/web/rodzina/wolna-wigilia-od-przyszlego-roku"),
    "brazil": ("BR", "Brazil", 11, "A minimum of 11 consecutive hours of rest between two working days.",
               "Consolidação das Leis do Trabalho (Decreto-Lei 5.452/1943), art. 66",
               "https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm",
               "National holidays (Leis 662/1949, 6.802/1980 and others), 20 November since Lei 14.759/2023; Carnival and Corpus Christi are optional and not included",
               "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14759.htm"),
    "mexico": ("MX", "Mexico", None, "No minimum rest between two working days in the chapter on the working day (arts. 58–68); instead ordinary plus overtime hours may not pass 12 a day (art. 68) and every six days worked give one paid rest day (art. 69).",
               "Ley Federal del Trabajo, arts. 58–69 (text in force, last reform DOF 14-05-2026)",
               "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf",
               "Ley Federal del Trabajo, art. 74 (election days not included)", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"),
    "united-states": ("US", "United States", None, "No federal minimum: the Fair Labor Standards Act sets no limit on the hours of employees 16 and over and has no daily-rest rule. Some states, sectors (for example transport hours of service) and contracts do.",
                      "Fair Labor Standards Act (US Department of Labor)", "https://www.dol.gov/agencies/whd/overtime",
                      "The 11 federal holidays of 5 U.S.C. 6103 as OPM lists them; a Saturday holiday is kept on the Friday before, a Sunday one on the Monday after",
                      "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/"),
    "ukraine": ("UA", "Ukraine", None, "The break between shifts must be at least twice the length of the previous shift, lunch break included; two shifts in a row are forbidden.",
                "Кодекс законів про працю України (КЗпП), стаття 59", "https://zakon.rada.gov.ua/laws/show/322-08",
                "Labour Code art. 73 as amended by Law 3006-IX (2023), Orthodox Easter and Trinity. While martial law lasts they are not days off (Law 2136-IX, art. 6 part 6: art. 73 of the Labour Code does not apply; read 26 November 2026 at zakon.rada.gov.ua/laws/show/2136-20)",
                "https://zakon.rada.gov.ua/laws/show/322-08"),
}
APP_REGION = {"ireland": "ireland", "germany": "germany", "spain": "spain", "france": "france", "italy": "italy",
              "netherlands": "netherlands", "poland": "poland", "brazil": "brazil", "mexico": "mexico",
              "united-states": "unitedStates", "ukraine": "ukraine"}


def git_show(path):
    out = subprocess.run(["git", "-C", APP, "show", f"{APP_REF}:{path}"], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(f"git show {APP_REF}:{path} failed: {out.stderr.strip()}")
    return out.stdout


# ------------------------------------------------------------------ dates

def easter(y):
    """Gregorian Easter Sunday (anonymous Gregorian algorithm)."""
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    return date(y, (h + l_ - 7 * m + 114) // 31, (h + l_ - 7 * m + 114) % 31 + 1)


def orthodox_easter(y):
    """Orthodox Easter Sunday as a Gregorian date (Meeus's Julian algorithm + 13 days, right for 1900–2099)."""
    a, b, c = y % 4, y % 7, y % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    return date(y, (d + e + 114) // 31, (d + e + 114) % 31 + 1) + timedelta(days=13)


def nth(y, month, weekday, n):
    """The n-th weekday (0 = Monday) of a month; n = -1 for the last."""
    if n > 0:
        first = date(y, month, 1)
        return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))
    last = date(y + month // 12, month % 12 + 1, 1) - timedelta(days=1)
    return last - timedelta(days=(last.weekday() - weekday) % 7)


def us_observed(d):
    return d - timedelta(days=1) if d.weekday() == 5 else d + timedelta(days=1) if d.weekday() == 6 else d


def national(region, y):
    """[(date, name, note)] of one year: the rules of the ShiftWise app (lib/feature/bank_holidays.dart), with names."""
    E = easter(y)
    e = lambda n: E + timedelta(days=n)  # noqa: E731
    d = lambda m, dd: date(y, m, dd)  # noqa: E731
    out = []
    if region == "ireland":
        feb1 = d(2, 1)
        out = [(d(1, 1), "New Year's Day"), (feb1 if feb1.weekday() == 4 else nth(y, 2, 0, 1), "St Brigid's Day"),
               (d(3, 17), "St Patrick's Day"), (e(1), "Easter Monday"), (nth(y, 5, 0, 1), "May bank holiday"),
               (nth(y, 6, 0, 1), "June bank holiday"), (nth(y, 8, 0, 1), "August bank holiday"),
               (nth(y, 10, 0, -1), "October bank holiday"), (d(12, 25), "Christmas Day"), (d(12, 26), "St Stephen's Day")]
    elif region == "germany":
        out = [(d(1, 1), "New Year's Day"), (e(-2), "Good Friday"), (e(1), "Easter Monday"), (d(5, 1), "Labour Day"),
               (e(39), "Ascension Day"), (e(50), "Whit Monday"), (d(10, 3), "Day of German Unity"),
               (d(12, 25), "Christmas Day"), (d(12, 26), "Second Day of Christmas")]
    elif region == "spain":
        out = [(d(1, 1), "New Year's Day"), (d(1, 6), "Epiphany"), (e(-2), "Good Friday"), (d(5, 1), "Labour Day"),
               (d(8, 15), "Assumption of Mary"), (d(10, 12), "National Day of Spain"), (d(11, 1), "All Saints' Day"),
               (d(12, 6), "Constitution Day"), (d(12, 8), "Immaculate Conception"), (d(12, 25), "Christmas Day")]
    elif region == "france":
        out = [(d(1, 1), "New Year's Day"), (e(1), "Easter Monday"), (d(5, 1), "Labour Day"), (d(5, 8), "Victory in Europe Day"),
               (e(39), "Ascension Day"), (e(50), "Whit Monday"), (d(7, 14), "National Day (14 July)"),
               (d(8, 15), "Assumption of Mary"), (d(11, 1), "All Saints' Day"), (d(11, 11), "Armistice Day"),
               (d(12, 25), "Christmas Day")]
    elif region == "italy":
        out = [(d(1, 1), "New Year's Day"), (d(1, 6), "Epiphany"), (E, "Easter Sunday"), (e(1), "Easter Monday"),
               (d(4, 25), "Liberation Day"), (d(5, 1), "Labour Day"), (d(6, 2), "Republic Day"), (d(8, 15), "Assumption of Mary"),
               *([(d(10, 4), "St Francis of Assisi")] if y >= 2026 else []), (d(11, 1), "All Saints' Day"),
               (d(12, 8), "Immaculate Conception"), (d(12, 25), "Christmas Day"), (d(12, 26), "St Stephen's Day")]
    elif region == "netherlands":
        kings = d(4, 26) if d(4, 27).weekday() == 6 else d(4, 27)
        out = [(d(1, 1), "New Year's Day"), (e(-2), "Good Friday"), (E, "Easter Sunday"), (e(1), "Easter Monday"),
               (kings, "King's Day"), (d(5, 5), "Liberation Day"), (e(39), "Ascension Day"), (e(49), "Whit Sunday"),
               (e(50), "Whit Monday"), (d(12, 25), "Christmas Day"), (d(12, 26), "Second Day of Christmas")]
    elif region == "poland":
        out = [(d(1, 1), "New Year's Day"), (d(1, 6), "Epiphany"), (E, "Easter Sunday"), (e(1), "Easter Monday"),
               (d(5, 1), "Labour Day"), (d(5, 3), "Constitution Day (3 May)"), (e(49), "Pentecost Sunday"),
               (e(60), "Corpus Christi"), (d(8, 15), "Assumption of Mary"), (d(11, 1), "All Saints' Day"),
               (d(11, 11), "Independence Day"), *([(d(12, 24), "Christmas Eve")] if y >= 2025 else []),
               (d(12, 25), "Christmas Day"), (d(12, 26), "Second Day of Christmas")]
    elif region == "brazil":
        out = [(d(1, 1), "New Year's Day"), (e(-2), "Good Friday"), (d(4, 21), "Tiradentes"), (d(5, 1), "Labour Day"),
               (d(9, 7), "Independence Day"), (d(10, 12), "Our Lady of Aparecida"), (d(11, 2), "All Souls' Day"),
               (d(11, 15), "Proclamation of the Republic"),
               *([(d(11, 20), "Black Consciousness Day (Zumbi)")] if y >= 2024 else []), (d(12, 25), "Christmas Day")]
    elif region == "mexico":
        out = [(d(1, 1), "New Year's Day"), (nth(y, 2, 0, 1), "Constitution Day (for 5 February)"),
               (nth(y, 3, 0, 3), "Benito Juárez's birthday (for 21 March)"), (d(5, 1), "Labour Day"),
               (d(9, 16), "Independence Day"),
               *([(d(10, 1), "Presidential inauguration")] if y >= 2024 and (y - 2024) % 6 == 0 else []),
               (nth(y, 11, 0, 3), "Revolution Day (for 20 November)"), (d(12, 25), "Christmas Day")]
    elif region == "united-states":
        fixed = [((1, 1), "New Year's Day"), ((6, 19), "Juneteenth National Independence Day"), ((7, 4), "Independence Day"),
                 ((11, 11), "Veterans Day"), ((12, 25), "Christmas Day")]
        for (m, dd), name in fixed:
            if name.startswith("Juneteenth") and y < 2021:
                continue
            o = us_observed(d(m, dd))
            out.append((o, name, "" if o == d(m, dd) else f"observed (falls on {d(m, dd):%A} {d(m, dd):%-d %B})"))
        nxt = us_observed(date(y + 1, 1, 1))
        if nxt.year == y:
            out.append((nxt, "New Year's Day", f"observed for 1 January {y + 1}, a Saturday"))
        out += [(nth(y, 1, 0, 3), "Birthday of Martin Luther King, Jr."), (nth(y, 2, 0, 3), "Washington's Birthday"),
                (nth(y, 5, 0, -1), "Memorial Day"), (nth(y, 9, 0, 1), "Labor Day"), (nth(y, 10, 0, 2), "Columbus Day"),
                (nth(y, 11, 3, 4), "Thanksgiving Day")]
        if us_observed(d(1, 1)).year != y:
            out = [h for h in out if h[0].year == y]
    elif region == "ukraine":
        p = orthodox_easter(y)
        note = "not a day off while martial law lasts (Law 2136-IX)"
        out = [(h[0], h[1], note) for h in [
            (d(1, 1), "New Year's Day"), (d(3, 8), "International Women's Day"), (p, "Easter (Orthodox)"),
            (p + timedelta(days=49), "Trinity (Orthodox)"), (d(5, 1), "Labour Day"),
            (d(5, 8), "Day of Remembrance and Victory over Nazism"), (d(6, 28), "Constitution Day"),
            (d(7, 15), "Statehood Day"), (d(8, 24), "Independence Day"), (d(10, 1), "Defenders Day"), (d(12, 25), "Christmas Day")]]
    return sorted((h[0], h[1], h[2] if len(h) > 2 else "") for h in out)


def uk_holidays():
    """{region: [(date, name, note)]} for 2019–2028: the app's dates, named from the gov.uk JSON (which must agree)."""
    dart = git_show("lib/feature/bank_holidays_data.dart")
    parts = re.split(r"BankRegion\.(\w+): \{", dart)
    app = {parts[i]: set(re.findall(r"'(\d{4}-\d\d-\d\d)'", parts[i + 1])) for i in range(1, len(parts), 2)}
    gov = json.load(open("sources/gov-uk-bank-holidays.json", encoding="utf-8"))
    out = {}
    for region, key in (("england-and-wales", "englandWales"), ("scotland", "scotland"), ("northern-ireland", "northernIreland")):
        events = [e for e in gov[region]["events"] if int(e["date"][:4]) in UK_YEARS]
        if {e["date"] for e in events} != app[key]:
            raise SystemExit(f"{region}: gov.uk dates differ from the app's bank_holidays_data.dart")
        out[region] = [(date.fromisoformat(e["date"]), e["title"].replace("’", "'"), e["notes"].lower()) for e in events]
    return out


def app_pins():
    """{app region: set of 2026 dates} from the app's test/bank_holidays_test.dart."""
    test = git_show("test/bank_holidays_test.dart")
    return {m.group(1): set(re.findall(r"'(\d{4}-\d\d-\d\d)'", m.group(2)))
            for m in re.finditer(r"expect\(y\(BankRegion\.(\w+)\), \{(.*?)\}\);", test, re.S)}


def main():
    holidays = uk_holidays()
    pins = app_pins()
    for region, app_key in APP_REGION.items():
        holidays[region] = [h for y in YEARS for h in national(region, y)]
        got = {h[0].isoformat() for h in national(region, 2026)}
        if got != pins[app_key]:
            raise SystemExit(f"{region} 2026: {sorted(got ^ pins[app_key])} differ from the app's tests")
    rows, hrows = [], []
    for region, (cc, name, hours, rule, law, law_url, scope, hsrc) in REGIONS.items():
        hs = holidays[region]
        years = UK_YEARS if region in ("england-and-wales", "scotland", "northern-ireland") else YEARS
        in_list = [h for h in hs if h[0].year == LIST_YEAR]
        rows.append({
            "region": region, "country_code": cc, "region_name": name, "min_daily_rest_hours": "" if hours is None else hours,
            "rest_rule": rule, "rest_law": law, "rest_law_url": law_url, "holidays_scope": scope, "holidays_source_url": hsrc,
            "holiday_years": f"{years[0]}–{years[-1]}", "holidays_in_2027": len(in_list),
            "holidays_2027": "; ".join(f"{h[0].isoformat()} {h[1]}" for h in in_list),
        })
        for dt, hname, note in hs:
            hrows.append({"region": region, "country_code": cc, "date": dt.isoformat(), "weekday": f"{dt:%A}", "name": hname, "note": note})
    os.makedirs("data", exist_ok=True)
    for stem, cols, data in ((DS, COLUMNS, rows), ("public-holidays", HOLIDAY_COLUMNS, hrows)):
        with open(f"data/{stem}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, cols, lineterminator="\n")
            w.writeheader()
            w.writerows({k: str(v) for k, v in r.items()} for r in data)
    meta = {
        "title": "Minimum daily rest between shifts and public holidays, by country",
        "version": VERSION,
        "license": "CC-BY-4.0",
        "url": PAGE,
        "sources": {
            "rest_rules": f"each row's rest_law_url, read on {READ}",
            "uk_bank_holidays": "https://www.gov.uk/bank-holidays.json (fetched 2026-11-26), Open Government Licence v3.0; "
                                f"the same dates as the ShiftWise app (lib/feature/bank_holidays_data.dart at {APP_REF})",
            "other_holidays": f"computed from the national rules in the ShiftWise app (lib/feature/bank_holidays.dart at {APP_REF}); "
                              "2026 equals the dates the app's tests pin (test/bank_holidays_test.dart)",
            "easter": "anonymous Gregorian algorithm; Orthodox Easter by Meeus's Julian algorithm + 13 days",
        },
        "rows": [{k: (v if isinstance(v, int) else str(v)) for k, v in r.items()} for r in rows],
        "holidays": hrows,
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{DS}: {len(rows)} regions, {len(hrows)} holidays")


if __name__ == "__main__":
    main()
