"""Generuje index.html (strona dla GitHub Pages) z arkusza „Zajęcia” w Plan_zajec_prowadzacych.xlsx.

Uwzględniane pola: prowadzący, dzień tygodnia, godzina rozpoczęcia, czas trwania, przedmiot (sala jest pomijana).
Pokazywane są tylko dni Pn–Pt; wpisy z soboty i niedzieli zostają w Excelu, ale nie trafiają na stronę.

Użycie:  python generuj_plan.py [plik.xlsx] [wynik.html]   (domyślnie: index.html obok skryptu)
"""
import json
import sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

import openpyxl

ROOT = Path(__file__).parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "Plan_zajec_prowadzacych.xlsx"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "index.html"


def minutes(t):
    return t.hour * 60 + t.minute


DAYS = ["Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela"]


def weekday(date, day_name):
    if hasattr(date, "weekday"):
        return date.weekday()
    return DAYS.index(str(day_name).strip())


def load(path):
    ws = openpyxl.load_workbook(path, read_only=True)["Zajęcia"]
    rows = ws.iter_rows(values_only=True)
    header = [str(h).strip() if h else "" for h in next(rows)]
    names = ("Prowadzący", "Data", "Dzień", "Od", "Do", "Przedmiot")
    col = {name: header.index(name) for name in names}
    seen = set()  # równoległe identyczne wpisy z tego samego dnia liczą się raz
    for r in rows:
        who, date, day, od, do, subj = (r[col[k]] for k in names)
        if not who or od is None or do is None:
            continue
        w = weekday(date, day)
        if w > 4:
            continue  # weekend pomijamy – plan pokazuje tylko Pn–Pt
        start, end = minutes(od), minutes(do)
        seen.add((str(who).strip(), w, start, end - start, str(subj or "").strip()))
    return [{"p": p, "w": w, "s": s, "d": d, "n": n} for p, w, s, d, n in sorted(seen)]


def load_komisje(path):
    wb = openpyxl.load_workbook(path, read_only=True)
    if "Komisje" not in wb.sheetnames:
        return []
    rows = wb["Komisje"].iter_rows(values_only=True)
    header = [str(h).strip() if h else "" for h in next(rows)]
    col = {name: header.index(name) for name in ("Komisja", "Data", "Od", "Do") if name in header}
    sala = header.index("Sala") if "Sala" in header else None
    out = []
    for r in rows:
        kid, date, od, do = (r[col[k]] for k in ("Komisja", "Data", "Od", "Do"))
        if not kid or not hasattr(date, "weekday") or od is None or do is None:
            continue  # pomija puste wiersze i notatki pod tabelą
        start = minutes(od)
        out.append({
            "k": str(kid).strip(),
            "date": date.strftime("%Y-%m-%d"),
            "w": date.weekday(),
            "s": start,
            "d": minutes(do) - start,
            "r": str(r[sala]).strip() if sala is not None and r[sala] else "",
        })
    return sorted(out, key=lambda k: (k["date"], k["s"], k["k"]))


def main():
    data = load(SRC)
    komisje = load_komisje(SRC)
    template = (ROOT / "plan_template.html").read_text(encoding="utf-8")
    generated = datetime.now(ZoneInfo("Europe/Warsaw")).strftime("%d.%m.%Y %H:%M")
    html = (template.replace("/*__DATA__*/[]", json.dumps(data, ensure_ascii=False))
                    .replace("/*__KOM__*/[]", json.dumps(komisje, ensure_ascii=False))
                    .replace("/*__GENERATED__*/", generated))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    people = len({e["p"] for e in data})
    print(f"Zapisano {OUT.name}: {people} prowadzących, {len(data)} zajęć w tygodniu, {len(komisje)} komisji.")


if __name__ == "__main__":
    main()
