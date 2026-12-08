# Arbeitsdokumentation

## Technischer Ablauf

1. Anforderungen F01–F14 und Risiken aus dem Analyse-Freeze übernommen.
2. Datenmodell für Profile, Werkzeuge und Reservationen erstellt.
3. Geschäftsregeln in Modell und transaktionalen Services umgesetzt.
4. Rollen, Views, Formulare und responsive Templates ergänzt.
5. Seed- und Erinnerungs-Command erstellt.
6. Testfälle T01–T18 implementiert und ausgeführt.
7. Fehler aus T18 im PDCA-Zyklus korrigiert.
8. Migration, Seed, Testlauf und Live-Start verifiziert.

## Git-Nachweise

| Commit | Inhalt |
|---|---|
| `6043911` | MVP F01–F14 und Tests als Ausgangsstand |
| `592b4bb` | Korrektur F13/T18: Erinnerungsflag ohne erneute Vollvalidierung |
| `30d9692` | Client-Prüfung F03/F04/F14 |

## Startnachweis

| Befehl | Ergebnis |
|---|---|
| `python manage.py migrate --noinput` | Migrationen vollständig angewendet |
| `python manage.py seed` | 5 Werkzeuge, 3 Mitglieder, 1 freiwillige Person |
| `python manage.py check` | 0 Beanstandungen |
| `python manage.py test -v 2` | 18 Tests bestanden |
| `python manage.py runserver 127.0.0.1:8765 --noreload` | Server gestartet; `/login/` = HTTP 200 |

## Nachvollziehbarkeit

Die Codekommentare in `lending/tests.py` nennen Test-ID und Anforderungs-ID. Die Testtabelle nennt zusätzlich Risiko, Eingabe, Erwartung, tatsächliches Ergebnis und Status.
