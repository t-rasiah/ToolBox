# Teil A – Analyse-Freeze

## Ausgangslage

Der Quartierverein Lindenhof ersetzt seine Excel-Liste durch eine Webanwendung. Der Kernprozess reicht von der Suche über Reservation und Ausgabe bis zur Rücknahme. Die Rollen sind Mitglied, ToolBox-System und freiwillige Person.

## A1 – Prozess

Die ausführliche Darstellung befindet sich in [02_diagramme.md](02_diagramme.md). Der Prozess enthält drei Rollen, beschriftete Entscheidungen und einen eigenen Schadenpfad.

## A2 – Prüfbare Anforderungen

| ID | Aktivität | Prüfbare Anforderung | Quelle | Umsetzung |
|---|---|---|---|---|
| F01 | AK2 | Katalog zeigt Name, Kategorie, Typ, Zustand und belegte Zeiträume; mindestens fünf Seed-Werkzeuge. | Z1, Z4 | enthalten |
| F02 | AK4/AK5 | Nicht stornierte, inklusiv überlappende Zeiträume für dasselbe Werkzeug werden abgelehnt; kein Datensatz entsteht. | Z1, Z4 | enthalten |
| F03 | AK4 | Höchstens sieben Tage und nie mehr als drei gleichzeitig aktive Reservationen pro Mitglied. | Z2 | enthalten |
| F04 | AK4 | Start und Ende liegen an einem Samstag zwischen 09:00 und 12:00 Uhr. | Z3 | enthalten |
| F05 | AK4/AK11 | Beschädigte oder unvollständige Werkzeuge bleiben bis zur Zustandskorrektur gesperrt. | Z6 | enthalten |
| F06 | AK4 | Elektrowerkzeug nur nach dokumentierter Einführung; Prüfung serverseitig. | Z7 | enthalten |
| F07 | AK7/AK8 | Elektrowerkzeug wird nur nach Kautionsbestätigung ausgegeben; gespeichert wird nur Ja/Nein. | Z8 | enthalten |
| F08 | AK7 | Telefonnummern sind nur für angemeldete Freiwillige sichtbar. | Z9 | enthalten |
| F09 | AK6 | Mitglieder stornieren nur eigene, noch nicht ausgegebene Reservationen. | Z10, Z12 | enthalten |
| F10 | AK7–AK9 | Ausgabe und Rücknahme sind serverseitig auf die Gruppe Freiwillige beschränkt. | Z5 | enthalten |
| F11 | AK10/AK11 | Rücknahme speichert genau einen Zustand, Zeitpunkt und bearbeitende freiwillige Person. | Z6 | enthalten |
| F12 | AK12 | Nach zwei verspäteten Rückgaben folgt eine Sperre für sechs Monate. | Z11 | enthalten |
| F13 | Erweiterung | Fälligkeitserinnerung wird genau einmal nur an das betroffene Mitglied gesendet. | Z13 | enthalten |
| F14 | AK2–AK11 | Kernfunktionen sind mobil bedienbar; sichtbare Labels und verständliche Regelmeldungen. | Z5, Z14 | enthalten |

## A3 – Risikoanalyse

| ID | Eintritt | Ausmass | Funktionales Risiko | Sicherheitsrisiko | konkrete Bedrohung |
|---|---:|---:|---:|---:|---|
| F01 | 3 | 3 | 9 | 2 | Externe Person könnte einen ungeschützten Katalog automatisiert auskundschaften. |
| F02 | 4 | 5 | 20 | 4 | Zwei parallele Requests könnten dasselbe Werkzeug doppelt buchen. |
| F03 | 4 | 4 | 16 | 3 | Mitglied umgeht Formulargrenzen mit manipuliertem POST. |
| F04 | 3 | 4 | 12 | 2 | Mitglied sendet Übergabezeit ausserhalb der Depotöffnung. |
| F05 | 3 | 5 | 15 | 3 | Mitglied versucht beschädigtes Werkzeug über direkte URL freizugeben. |
| F06 | 3 | 5 | 15 | 4 | Mitglied ohne Einführung manipuliert Werkzeug-ID. |
| F07 | 3 | 4 | 12 | 3 | Mitglied ruft Ausgabe-Endpunkt direkt auf und täuscht Kaution vor. |
| F08 | 3 | 5 | 15 | 5 | Mitglied versucht fremde Telefonnummern über Listen oder IDs abzurufen. |
| F09 | 4 | 5 | 20 | 5 | Mitglied ersetzt ID in der Storno-URL. |
| F10 | 3 | 4 | 12 | 3 | Mitglied fälscht Ausgabe oder Rücknahme per direktem POST. |
| F11 | 3 | 4 | 12 | 3 | Unberechtigte Person versucht Schadenstatus zu verändern. |
| F12 | 3 | 4 | 12 | 4 | Gesperrtes Mitglied umgeht Clientanzeige und reserviert direkt. |
| F13 | 2 | 2 | 4 | 2 | Wiederholter Job könnte Spam oder Mehrfachversand verursachen. |
| F14 | 4 | 3 | 12 | 1 | Unbegrenzte Texte könnten mobile Bedienung stören. |

## A4 – Portfolio und Testfolge

- **hoch funktional / hoch Sicherheit:** F02, F03, F05, F06, F08, F09, F12. Je mindestens positiver und negativer beziehungsweise Grenzwerttest; Manipulation serverseitig prüfen.
- **hoch funktional / tiefer Sicherheit:** F04, F07, F10, F11, F14. Geschäftsregeln und Rollen mit Grenzwerten testen.
- **tiefer funktional / hoch Sicherheit:** keine Anforderung nach gewählten Schwellenwerten.
- **tiefer funktional / tiefer Sicherheit:** F01 und F13. Grundfunktion sowie Datenschutz beziehungsweise Idempotenz prüfen.

## A5 – Systemzuordnung

| ID | Client-Core | Client-Funktionalität | Server | Begründung |
|---|:---:|:---:|:---:|---|
| F01 | ✓ |  | ✓ | Darstellung im Client; Datenquelle und Zugriff im Server. |
| F02 |  |  | ✓ | Kollisionsschutz muss atomar und manipulationssicher sein. |
| F03 |  | ✓ | ✓ | Sofortige Rückmeldung im Browser, verbindliche Prüfung im Server. |
| F04 |  | ✓ | ✓ | Browser unterstützt Eingabe; Server verhindert Umgehung. |
| F05 | ✓ |  | ✓ | Zustand wird angezeigt und serverseitig durchgesetzt. |
| F06 |  |  | ✓ | Einführung ist eine Berechtigung und darf nicht vertraut werden. |
| F07 |  | ✓ | ✓ | Checkbox unterstützt Bedienung; Ausgabe-Regel bleibt serverseitig. |
| F08 | ✓ |  | ✓ | Sichtbarkeit und Datenabfrage sind rollenabhängig. |
| F09 |  |  | ✓ | Eigentumsprüfung und Statuswechsel müssen gemeinsam erfolgen. |
| F10 | ✓ |  | ✓ | Navigation wird angepasst; Berechtigung im Server. |
| F11 |  | ✓ | ✓ | Auswahl im Formular; Auditdaten und Zustand im Server. |
| F12 | ✓ |  | ✓ | Sperre kann angezeigt werden, verbindliche Ablehnung im Server. |
| F13 |  |  | ✓ | Empfängerwahl und Einmaligkeit sind serverseitig. |
| F14 | ✓ | ✓ | ✓ | Responsive Oberfläche, Formularhilfe und serverseitige Fehlermeldungen. |
