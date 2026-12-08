# C3 – PDCA-Protokoll

## Zyklus 1 – F13 / T18: einmalige Erinnerung

| Phase | Inhalt |
|---|---|
| Plan | T18 soll beweisen, dass der Erinnerungs-Command bei zwei Läufen genau eine E-Mail sendet. Erfolgskriterium: 1 E-Mail, `reminder_sent=True`, zweiter Lauf ohne Versand. |
| Do | Ausgangsstand Commit `6043911`. Der erste Lauf scheiterte beim Setzen des Flags, weil `save()` die gesamte historische Reservation erneut validierte. Der Command wurde auf eine gezielte, bedingte Aktualisierung des Flags geändert. Korrigierter Stand Commit `592b4bb`. |
| Check | `python manage.py test -v 2` erneut ausgeführt. T18: bestanden. Erster Command-Lauf: 1 Erinnerung; zweiter Lauf: 0. Gesamtlauf: 18 von 18 Tests bestanden. |
| Act | F13 wird dauerhaft so konkretisiert: Das Idempotenz-Flag wird atomar und ohne Veränderung anderer Reservationsdaten gesetzt. Historische Datensätze werden bei diesem reinen Statusschritt nicht fachlich neu bewertet. Test T18 bleibt als Regressionstest erhalten. |

## Rückwirkung auf die Analyse

Der Analyse-Freeze nannte «genau einmal», aber nicht, dass die Flag-Aktualisierung unabhängig von einer erneuten Gesamtvalidierung der Reservation sein muss. Diese Präzisierung wird gemäss Freeze-Regel nicht rückwirkend in Teil A überschrieben, sondern hier dokumentiert.

## Messbarer Abschluss

- Vor Korrektur: 17 Tests bestanden, T18 mit `ValidationError` abgebrochen.
- Nach Korrektur: 18 Tests bestanden, 0 Fehler.
- Der wiederholte Command versendet keine zweite Nachricht.
