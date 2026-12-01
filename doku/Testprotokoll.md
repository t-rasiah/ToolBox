# C1/C2 – Testprotokoll

Testentwurf; Herkunft siehe Prompt-Protokoll. Der gemeldete lokale Erstlauf vom 01.12.2026 ergab 19/19 bestandene Tests in 0.221 s. Abschlusstest noch offen. Alle IDs T01–T19 sind in `lending/tests.py` abgebildet. Testdaten: A = Mitglied mit Einführung, B = Mitglied ohne Einführung, V = Freiwillige; Start S = kommender Samstag + 7 Tage, 10:00 Uhr; E = S + 7 Kalendertage. Jeder Test nutzt eine frische Testdatenbank bzw. isolierten Testzustand.

| Test | Anf-ID | R/S | Vorbedingung | Schritt / Eingabe | Erwartet | Tatsächlich | Status |
|---|---|---|---|---|---|---|---|
| T01 | F03 | 16/4 | A, 3 freie Handwerkzeuge | 3 gleichzeitig S–E buchen | 3 Reservationen | Erstlauf: ok | bestanden |
| T02 | F03 | 16/4 | A, bereits 3 Buchungen | 4. über Dienst versuchen | Ablehnung, weiterhin 3 | Erstlauf: ok | bestanden |
| T03 | F05 | 20/5 | A hat Werkzeug S–E | B bucht E–E+7 Tage | 2 Reservationen, keine Überschneidung | Erstlauf: ok | bestanden |
| T04 | F05 | 20/5 | A hat Werkzeug S–E | B bucht dasselbe S–E | Ablehnung, weiterhin 1 | Erstlauf: ok | bestanden |
| T05 | F06 | 15/5 | A hat Einführung | Elektrowerkzeug reservieren | gespeichert | Erstlauf: ok | bestanden |
| T06 | F06 | 15/5 | B ohne Einführung | direkter POST Elektroreservation | Fehlermeldung, kein Datensatz | Erstlauf: ok | bestanden |
| T07 | F08 | 16/5 | A hat Reservation | POST eigene Storno-URL | 302, storniert | Erstlauf: ok | bestanden |
| T08 | F08 | 16/5 | A hat Reservation, B eingeloggt | GET und POST fremde Storno-ID | 405 bzw. 403, unverändert | Erstlauf: ok | bestanden |
| T09 | F09 | 15/5 | A reserviert, V eingeloggt | Ausgabe-POST zu S | Status ausgegeben | Erstlauf: ok | bestanden |
| T10 | F09 | 15/5 | A reserviert, A eingeloggt | direkter Ausgabe-POST | 403, unverändert | Erstlauf: ok | bestanden |
| T11 | F11 | 20/5 | V hat Werkzeug ausgegeben | Zustand ok zurücknehmen | Werkzeug nicht gesperrt | Erstlauf: ok | bestanden |
| T12 | F11 | 20/5 | V hat Werkzeug ausgegeben | beschädigt zurücknehmen, B bucht direkt | gesperrt, Ablehnung | Erstlauf: ok | bestanden |
| T13 | F17 | 15/5 | B ohne Einführung | V bestätigt Einführung | B hat Einführung | Erstlauf: ok | bestanden |
| T14 | F17 | 15/5 | B ohne Einführung | B sendet POST eigene Einführung | 403, keine Änderung | Erstlauf: ok | bestanden |
| T15 | F12 | 9/5 | A hat private Telefonnummer | B ruft Depot auf, prüft Katalog | 403, Nummer nicht im HTML | Erstlauf: ok | bestanden |
| T16 | F07 | 12/4 | A reserviert Elektro, V gibt zu S aus | ohne Kaution, danach mit | zuerst Fehler, danach ausgegeben mit Kaution | Erstlauf: ok | bestanden |
| T17 | F02 | 9/3 | A, freies Werkzeug | S–E+7 Tage buchen | Ablehnung | Erstlauf: ok | bestanden |
| T18 | F04/F10 (PDCA) | 9/3, 12/3 | Ausgabe zu S | Rücknahme zu S minus 1 Minute | Ablehnung, Status ausgegeben | Erstlauf: ok; isolierter Check siehe PDCA | bestanden |
| T19 | F04/F10 | 9/3, 12/3 | Ausgabe zu S | Rücknahme am Sonntag nach E | gespeichert, tatsächliche Zeit erfasst | Erstlauf: ok | bestanden |

Sicherheitstests: T06, T08, T10, T14, T15. Pflichtkandidaten des oberen rechten Quadranten: F03/F05/F06/F08/F09/F11/F17 je zwei Fälle. Zusätzliche manuelle Prüfungen: F01 Verfügbarkeit, F04 Öffnungszeiten, F10 ungültiger Zustand, F15 360px im Browser, F16 JavaScript-Grenzwert. Parallelität (F05/F03) separat mit echter SQLite-Datei und getrennten Verbindungen prüfen; die sequenziellen Tests T03/T04 reichen dafür nicht.

## Ausführung
`python manage.py test -v 2`. Ausgabe speichern und pro Test die Resultate eintragen. Die Test-ID steht in jedem Methodennamen; der gemeldete lokale Erstlauf war erfolgreich. Abschlusstest erneut ausführen.
