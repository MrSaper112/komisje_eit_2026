# komisje_eit_2026

Tygodniowy plan zajęć prowadzących (widok jak w USOS), generowany z pliku `Plan_zajec_prowadzacych.xlsx`.

## Pliki

| Plik | Co to jest |
| --- | --- |
| `Plan_zajec_prowadzacych.xlsx` | Dane źródłowe – arkusz „Zajęcia” |
| `generuj_plan.py` | Skrypt: czyta Excela i tworzy `index.html` |
| `plan_template.html` | Szablon strony (wygląd i logika) |
| `index.html` | Gotowa strona – można ją otworzyć lokalnie w przeglądarce |
| `.github/workflows/pages.yml` | Automatyczna publikacja na GitHub Pages |

## Aktualizacja planu

1. Zmień dane w `Plan_zajec_prowadzacych.xlsx` (arkusz „Zajęcia”).
2. Lokalnie (opcjonalnie, żeby podejrzeć):
   ```
   pip install -r requirements.txt
   python generuj_plan.py
   ```
3. Zrób commit i push na `main` – GitHub Actions sam wygeneruje i opublikuje stronę.

## Pierwsze włączenie GitHub Pages

1. Wypchnij repozytorium na GitHub.
2. **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Uruchom workflow (zakładka **Actions → Publikacja planu na GitHub Pages → Run workflow**) albo zrób dowolny push na `main`.
4. Adres strony pojawi się w podsumowaniu workflow, zwykle `https://<użytkownik>.github.io/komisje_eit_2026/`.

> Strona na GitHub Pages jest publiczna (w darmowym planie GitHub także repozytorium musi być publiczne), więc plan i plik Excel będą widoczne dla każdego.
