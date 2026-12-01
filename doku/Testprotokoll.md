# C1/C2 – Referenz-Testprotokoll

KI-entworfene Beispiele, kein eigenständig erstelltes Testfall-Design. Tatsächliche Resultate erst nach Ausführung eintragen. Alle IDs T01–T19 sind in `lending/tests.py` abgebildet. Testdaten: A = Mitglied mit Einführung, B = Mitglied ohne Einführung, V = Freiwillige; Start S = kommender Samstag + 7 Tage, 10:00 Uhr; E = S + 7 Kalendertage. Jeder Test nutzt eine frische Testdatenbank bzw. isolierten Testzustand.

| Test | Anf-ID | R/S | Vorbedingung | Schritt / Eingabe | Erwartet | Tatsächlich | Status |
|---|---|---|---|---|---|---|---|
| T01 | F03 | 16/4 | A, 3 freie Handwerkzeuge | 3 gleichzeitig S–E buchen | 3 Reservationen | offen | nicht ausgeführt |
| T02 | F03 | 16/4 | A, bereits 3 Buchungen | 4. über Dienst versuchen | Ablehnung, weiterhin 3 | offen | nicht ausgeführt |
| T03 | F05 | 20/5 | A hat Werkzeug S–E | B bucht E–E+7 Tage | 2 Reservationen, keine Überschneidung | offen | nicht ausgeführt |
| T04 | F05 | 20/5 | A hat Werkzeug S–E | B bucht dasselbe S–E | Ablehnung, weiterhin 1 | offen | nicht ausgeführt |
| T05 | F06 | 15/5 | A hat Einführung | Elektrowerkzeug reservieren | gespeichert | offen | nicht ausgeführt |
| T06 | F06 | 15/5 | B ohne Einführung | direkter POST Elektroreservation | Fehlermeldung, kein Datensatz | offen | nicht ausgeführt |
| T07 | F08 | 16/5 | A hat Reservation | POST eigene Storno-URL | 302, storniert | offen | nicht ausgeführt |
| T08 | F08 | 16/5 | A hat Reservation, B eingeloggt | GET und POST fremde Storno-ID | 405 bzw. 403, unverändert | offen | nicht ausgeführt |
| T09 | F09 | 15/5 | A reserviert, V eingeloggt | Ausgabe-POST zu S | Status ausgegeben | offen | nicht ausgeführt |
| T10 | F09 | 15/5 | A reserviert, A eingeloggt | direkter Ausgabe-POST | 403, unverändert | offen | nicht ausgeführt |
| T11 | F11 | 20/5 | V hat Werkzeug ausgegeben | Zustand ok zurücknehmen | Werkzeug nicht gesperrt | offen | nicht ausgeführt |
| T12 | F11 | 20/5 | V hat Werkzeug ausgegeben | beschädigt zurücknehmen, B bucht direkt | gesperrt, Ablehnung | offen | nicht ausgeführt |
| T13 | F17 | 15/5 | B ohne Einführung | V bestätigt Einführung | B hat Einführung | offen | nicht ausgeführt |
| T14 | F17 | 15/5 | B ohne Einführung | B sendet POST eigene Einführung | 403, keine Änderung | offen | nicht ausgeführt |
| T15 | F12 | 9/5 | A hat private Telefonnummer | B ruft Depot auf, prüft Katalog | 403, Nummer nicht im HTML | offen | nicht ausgeführt |
| T16 | F07 | 12/4 | A reserviert Elektro, V gibt zu S aus | ohne Kaution, danach mit | zuerst Fehler, danach ausgegeben mit Kaution | offen | nicht ausgeführt |
| T17 | F02 | 9/3 | A, freies Werkzeug | S–E+7 Tage buchen | Ablehnung | offen | nicht ausgeführt |

| T18 | F04/F10 (PDCA) | 9/3, 12/3 | Ausgabe zu S | Rücknahme zu S minus 1 Minute | Ablehnung, Status ausgegeben | Django offen; isolierter Check siehe PDCA | nicht in Django ausgeführt |
| T19 | F04/F10 | 9/3, 12/3 | Ausgabe zu S | Rücknahme am Sonntag nach E | gespeichert, tatsächliche Zeit erfasst | offen | nicht ausgeführt |

Sicherheitstests: T06, T08, T10, T14, T15. Pflichtkandidaten des oberen rechten Quadranten: F03/F05/F06/F08/F09/F11/F17 je zwei Fälle. Zusätzliche manuelle Prüfungen: F01 Verfügbarkeit, F04 Öffnungszeiten, F10 ungültiger Zustand, F15 360px im Browser, F16 JavaScript-Grenzwert. Parallelität (F05/F03) separat mit echter SQLite-Datei und getrennten Verbindungen prüfen; die sequenziellen Tests T03/T04 reichen dafür nicht.

## Ausführung
`python manage.py test -v 2`. Ausgabe speichern und pro Test die Resultate eintragen. Die Test-ID steht in jedem Methodennamen; die Tests wurden nicht in Django ausgeführt, da das Paket in der KI-Umgebung fehlt.
