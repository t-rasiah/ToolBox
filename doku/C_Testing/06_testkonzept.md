# Teil C – Testkonzept und Testprotokoll

## Ausführung

```text
Befehl: python manage.py test -v 2
Django: 6.0.8
Ergebnis: Ran 18 tests in 19.829s – OK
Systemprüfung: 0 Beanstandungen
```

## Testtabelle

| Test-ID | Anf-ID | Risiko funkt./sich. | Vorbedingung | Schritte / Eingabe | Erwartet | Tatsächlich | Status |
|---|---|---:|---|---|---|---|---|
| T01 | F01/F08 | 9/2, 15/5 | Mitglied angemeldet; Werkzeug vorhanden | Katalog öffnen | Werkzeugdaten sichtbar, Telefonnummer nicht sichtbar | Daten sichtbar; Telefonnummer nicht enthalten | bestanden |
| T02 | F02 | 20/4 | bestehende Reservation | zweiter Zeitraum berührt bestehendes Ende inklusiv | Ablehnung; Zahl der Datensätze bleibt 1 | `ValidationError`; 1 Datensatz | bestanden |
| T03 | F03 | 16/3 | freie Werkzeuge | genau 7 Tage und danach 7 Tage + 1 Minute anlegen | 7 Tage akzeptiert; Überschreitung abgelehnt | Grenzwert akzeptiert; +1 Minute abgelehnt | bestanden |
| T04 | F03 | 16/3 | drei gleichzeitige Reservationen | vierte Reservation direkt im Service anlegen | serverseitige Ablehnung | `ValidationError` | bestanden |
| T05 | F04 | 12/2 | Mitglied und freies Werkzeug | Freitag sowie Samstag 08:00 per Service senden | beide Werte abgelehnt | beide Requests abgelehnt | bestanden |
| T06 | F05 | 15/3 | Werkzeug beschädigt | Reservation direkt anlegen | keine Reservation | `ValidationError` | bestanden |
| T07 | F06 | 15/4 | Elektrowerkzeug; Mitglied ohne Einführung | manipulierte Reservation senden; danach Einführung setzen und wiederholen | zuerst Ablehnung, danach Erfolg | genau so eingetreten | bestanden |
| T08 | F07 | 12/3 | Elektrowerkzeug reserviert | Ausgabe ohne und mit Kautionsbestätigung | ohne Ablehnung; mit Status `ausgegeben` | Regel eingehalten | bestanden |
| T09 | F08 | 15/5 | Telefonnummer gespeichert | als Mitglied Katalog, als Freiwillige Depot öffnen | Mitglied sieht keine Nummer; Freiwillige sieht sie | rollenabhängige Sichtbarkeit bestätigt | bestanden |
| T10 | F09 | 20/5 | Reservation gehört anderem Mitglied | fremde ID per POST an Storno-URL | HTTP 403; Status unverändert | HTTP 403; `reserviert` | bestanden |
| T11 | F09 | 20/5 | eigene Reservation | Storno-URL per GET aufrufen | HTTP 405; keine Änderung | HTTP 405; Status unverändert | bestanden |
| T12 | F10 | 12/3 | Mitglied angemeldet | Depot und Ausgabe-Endpunkt direkt aufrufen | HTTP 403 | beide Requests HTTP 403 | bestanden |
| T13 | F11/F05 | 12/3, 15/3 | Werkzeug ausgegeben | als beschädigt zurücknehmen | Rückgabe-Auditdaten und Zustand `beschädigt` | Status, Person, Zeit und Zustand gespeichert | bestanden |
| T14 | F12 | 12/4 | ein Mitglied; zwei verspätete Rückgaben | beide Rückgaben erfassen; neue Reservation versuchen | Zähler 2, Sperre ca. 6 Monate, neue Reservation abgelehnt | alle drei Bedingungen erfüllt | bestanden |
| T15 | F14 | 12/1 | Mitglied angemeldet | Reservationsseite rendern | Viewport und sichtbare Labels vorhanden | Viewport und beide Labels gefunden | bestanden |
| T16 | F02/F09 | 20/4, 20/5 | stornierte Reservation | gleichen Zeitraum durch anderes Mitglied buchen | Zeitraum wieder verfügbar | neue Reservation angelegt | bestanden |
| T17 | F01/B1 | 9/2 | leere Testdatenbank | Seed-Command zweimal ausführen | weiterhin genau 5 Werkzeuge, 3 Mitglieder, 1 Freiwillige, 2 Elektrowerkzeuge | alle Mengen stimmen; keine Duplikate | bestanden |
| T18 | F13 | 4/2 | fällige ausgegebene Reservation mit E-Mail | Erinnerungs-Command zweimal ausführen | genau eine E-Mail; Flag gesetzt | 1 E-Mail, zweiter Lauf 0, Flag `True` | bestanden |

## Sicherheitsangriffe

Mindestens die folgenden Tests handeln absichtlich nicht wie ein ordentlicher Benutzer:

- T02: konkurrierende beziehungsweise kollidierende Buchung
- T04: vierte gleichzeitige Reservation per Service
- T05: manipulierte Übergabezeit
- T07: Elektrowerkzeug ohne Einführung
- T10: fremde ID in der Storno-URL
- T11: Zustandsänderung per GET
- T12: direkte Freiwilligen-Endpunkte als Mitglied
- T14: Reservierungsversuch trotz Sperre

## Abdeckung der höchsten Risiken

F02 und F09 haben je funktionales Risiko 20 und werden jeweils durch positive sowie negative beziehungsweise Grenztests abgedeckt. F08 und F09 haben Sicherheitsrisiko 5; T01/T09 prüfen den Datenschutz, T10/T11 die Eigentums- und Methodenprüfung. F06 und F12 mit Sicherheitsrisiko 4 werden in T07 und T14 serverseitig geprüft.
