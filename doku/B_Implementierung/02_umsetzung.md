# Teil B – Umsetzung

## Architektur

Die Anwendung besteht aus der Django-Projektkonfiguration `toolbox` und der Fach-App `lending`. Verbindliche Regeln liegen in `lending/models.py` und `lending/services.py`. Views koordinieren HTTP-Anfragen; Templates, CSS und JavaScript bilden die mobile Oberfläche.

```mermaid
flowchart TD
  B[Browser: Templates, CSS, JS] --> V[Views und Formulare]
  V --> S[Services mit Transaktionen]
  S --> M[Modelle mit Validierung]
  M --> D[(SQLite)]
  V --> A[Django Auth und Gruppen]
```

## Umsetzung pro Anforderung

| ID | Umsetzung | wichtigste Dateien | automatisierter Nachweis |
|---|---|---|---|
| F01 | Katalog, fünf Seed-Werkzeuge, belegte Zeiträume | `catalogue.html`, `seed.py` | T01, T17 |
| F02 | inklusive Überlappungsprüfung und Transaktion mit Werkzeugsperre | `models.py`, `services.py` | T02, T16 |
| F03 | Dauer und maximale Gleichzeitigkeit im Modell, Sofortprüfung im Browser | `models.py`, `reservation.js` | T03, T04 |
| F04 | Samstag 09:00–12:00 in Client und Server | `models.py`, `reservation.js` | T05 |
| F05 | Zustandsprüfung und Zustandsverwaltung | `models.py`, `views.py` | T06, T13 |
| F06 | Einführungsstatus und serverseitige Ablehnung | `models.py`, `edit_training.html` | T07 |
| F07 | Kautionsbestätigung vor Ausgabe von Elektrowerkzeug | `services.py`, `issue.html` | T08 |
| F08 | Telefonnummer nur im Freiwilligen-Dashboard | `volunteer_dashboard.html`, Rollen-Dekorator | T01, T09 |
| F09 | Eigentumsprüfung, Statusprüfung, POST-only | `services.py`, `views.py` | T10, T11, T16 |
| F10 | Rollen-Dekorator für Ausgabe und Rücknahme | `decorators.py`, `views.py` | T12 |
| F11 | Rückgabezustand, Zeitpunkt, Bearbeiter und Werkzeugstatus | `services.py` | T13 |
| F12 | Verspätungszähler und Sperrdatum | `services.py`, `models.py` | T14 |
| F13 | idempotenter Management-Command | `send_reminders.py` | T18 |
| F14 | responsive Karten/Tabellen, Labels, Fehlermeldungen | `style.css`, Templates | T15 |

## Schutz gegen parallele Doppelbuchung

`create_reservation()` läuft in einer Datenbanktransaktion und sperrt die Werkzeugzeile mit `select_for_update()`. Erst danach wird die inklusive Überlappungsprüfung ausgeführt und gespeichert. Damit werden Prüfung und Speicherung nicht als voneinander unabhängige Schritte behandelt.

## Rollen

- **Mitglied:** Katalog, eigene Reservationen, neue Reservation, eigenes Storno.
- **Freiwillige:** Depotübersicht, Telefonnummern, Einführung, Ausgabe, Rücknahme und Werkzeugzustand.
- Direkte URL-Aufrufe werden serverseitig durch `group_required()` abgewiesen.

## Datenmodell

- `UserProfile`: Telefon, Einführung, Verspätungen, Sperrdatum
- `Tool`: Name, Kategorie, Werkzeugtyp, Zustand, Beschreibung
- `Reservation`: Zeitraum, Status, Kaution, Ausgabe- und Rücknahme-Auditdaten, Erinnerung

## Erweiterungen über den ursprünglichen MVP-Schnitt

F12 und F13 waren im Analyse-Freeze zurückgestellt. Sie sind nun umgesetzt und getestet, damit jede dokumentierte Anforderung einen ausführbaren Nachweis besitzt.
