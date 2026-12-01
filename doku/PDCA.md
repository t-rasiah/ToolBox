# C3 – PDCA-Protokoll

Befund aus der Implementierung; isolierter Test und gemeldeter lokaler Django-Testlauf werden getrennt dokumentiert.

| Phase | Inhalt |
|---|---|
| Plan | F04/F10, T18: Eine Rücknahme vor der Ausgabezeit war nicht ausgeschlossen. Ursache: Der Service prüfte den Status, aber nicht die zeitliche Reihenfolge. Ziel: T18 muss die Rücknahme ablehnen und Status sowie Rücknahmezeit unverändert lassen. |
| Do | Testzeiten T11/T12 korrigiert, T18/T19 ergänzt. In `lending/services.py`, `take_back`, wird jetzt die Zeit einmal erfasst und mit `issued_at` verglichen. |
| Check | Isolierter Test `python tools/check_return_logic.py`: vorher FAIL (Exit 1), nachher PASS (Exit 0). Python-Syntaxprüfung Exit 0. In der ursprünglichen Umgebung war Django nicht verfügbar. Der anschliessend vom Nutzer gemeldete lokale Lauf am 01.12.2026 bestand alle 19 Tests, einschliesslich T18 und T19 (0.221 s). Originalausgaben in `pruefungen/`. |
| Act | Ergänzung zur Referenzanalyse F04/F10: Rücknahmezeit darf nicht vor Ausgabezeit liegen; verspätete tatsächliche Rücknahmen werden weiterhin gespeichert. Künftig Zeitpunkte in Tests für Ausgabe und Rücknahme explizit setzen. Die markierte A-Fassung bleibt unverändert. |

## Git-Nachweis

- Vorher: `81e1754f28067a1f3201fd6032fbdfa32fac13b6` – Befund und T18/T19.
- Nachher: `eb1fe7d564383b333c38c7640e057255dbe5e4e0` – serverseitige Korrektur.

## Reproduktion

```powershell
python tools/check_return_logic.py
python manage.py test lending.tests.ToolBoxTests.test_T18_return_before_issue_denied -v 2
```

Der isolierte Check lädt die tatsächliche Funktion aus dem Quelltext und ersetzt die DB, Authentifizierung und Zeit durch Test-Doubles. Er belegt nur die Logik für T18, nicht den Django-Request, die Datenbankintegration oder die Authentifizierung. Der zweite Befehl dient der erneuten gezielten Abschlussprüfung.

## Nächster PDCA-Kandidat

F05/F03: echte parallele POSTs mit separaten DB-Verbindungen und dateibasierter SQLite-DB. Ziel: Bei gleichzeitiger identischer Reservation genau eine erfolgreiche Speicherung; bei vier parallelen Reservationen desselben Mitglieds höchstens drei. Die bisherigen Django-TestCases prüfen hauptsächlich sequentiell. Das Risiko ist weiterhin relevant (F05 funktional 20, Sicherheit 5).
