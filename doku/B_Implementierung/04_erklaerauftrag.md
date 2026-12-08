# B3 – Erklärauftrag

## 1. Wo wird eine Doppelbuchung verhindert?

Die Bedingung für zwei inklusive Zeiträume steht in `lending/models.py`, Zeilen 77–80:

```python
return start_a <= end_b and end_a >= start_b
```

Die produktive Datenbankabfrage verwendet dieselbe Logik in `lending/models.py`, Zeilen 109–113: Eine bestehende Reservation kollidiert, wenn ihr Start vor oder gleich dem neuen Ende liegt und ihr Ende nach oder gleich dem neuen Start liegt. In `lending/services.py`, Zeilen 18–24, wird das Werkzeug innerhalb einer Transaktion mit `select_for_update()` gesperrt. Darum können zwei fast gleichzeitige Requests die Prüfung nicht unabhängig voneinander bestehen.

## 2. Was geschieht bei der Storno-URL einer fremden Reservation?

Die View akzeptiert nur POST (`lending/views.py`, Zeilen 42–53). Danach lädt `cancel_reservation()` den Datensatz mit Sperre und vergleicht die gespeicherte `member_id` mit der ID der angemeldeten Person (`lending/services.py`, Zeilen 28–37). Bei einer fremden ID wird `PermissionDenied` ausgelöst; Django antwortet mit HTTP 403. Der Status der Reservation bleibt unverändert. T10 prüft genau diesen Angriff.

## 3. Welche Regel wird im Client und im Server geprüft?

Die Depotzeit und die maximale Dauer werden im Browser durch `lending/static/lending/reservation.js` geprüft. Das Formular zeigt dadurch sofort eine verständliche Meldung. Verbindlich wird dieselbe Regel in `lending/models.py`, Zeilen 82–97, geprüft: Samstag, 09:00 bis 12:00 Uhr und höchstens sieben Tage.

Die Prüfung im Client allein genügt nicht, weil ein Mitglied JavaScript deaktivieren oder einen eigenen POST-Request senden kann. Darum speichert das Modell nur Daten, die auch die Serverprüfung bestehen. T03 und T05 prüfen die Grenzwerte direkt auf der Serverseite.
