# Teil A – Anforderungsanalyse

Ausgearbeitetes Lernbeispiel; Herkunft siehe Prompt-Protokoll. Die eigenständig eingereichte Freeze-Fassung muss separat und unverändert erhalten bleiben. Quelle: Interview Z1–Z14 und Unterrichtsmodell. Zählung, Termine und Risikowerte sind Annahmen, keine Messwerte.

## A1 – BPMN
![BPMN Reservation](diagramme/reservation.svg)
![BPMN Ausgabe und Rücknahme](diagramme/ausleihe.svg)

Festlegungen: sieben lokale Kalendertage; beide Solltermine Samstag 09–12 Uhr; positive Dauer; Intervalle [Start, Ende); höchstens drei gleichzeitig aktive Werkzeuge inkl. Reservationen; Einführung allgemein vor Reservation und Ausgabe; Kaution bar bei Ausgabe; beschädigte und unvollständige Werkzeuge sperren; eigene noch nicht ausgegebene Reservation stornierbar. Tatsächliche verspätete Rücknahmen müssen erfasst werden können (Klärung Z3). Reparaturfreigabe durch Freiwillige. Bereits bestehende Reservationen bleiben sichtbar, Ausgabe bei Sperre verboten. Z11 und Z13 zurückgestellt.

## A2 – Anforderungen
| ID | Aktivität | Prüfkriterium | Quelle | MVP |
|---|---|---|---|---|
| F01 | AK2 | Katalog zeigt Namen und Verfügbarkeit im gewählten Zeitraum. | Z1 | Ja |
| F02 | AK4 | Positive Dauer, höchstens 7 Kalendertage. | Z2 | Ja |
| F03 | AK4 | Viertes gleichzeitig reserviertes/ausgeliehenes Werkzeug ablehnen. | Z2 | Ja |
| F04 | AK4/11 | Solltermine und reguläre Ausgabe nur Samstag 09–12 Uhr. Tatsächliche Rücknahme auch verspätet erfassen. | Z3 | Ja |
| F05 | AK4/6 | Überlappende Reservation desselben Werkzeugs ablehnen. | Z4 | Ja |
| F06 | AK4/11 | Elektrowerkzeug nur mit erfasster Einführung reservieren/ausgeben. | Z7 | Ja |
| F07 | AK10/11 | Elektro-Ausgabe nur mit bestätigter Kaution CHF 50. | Z8 | Ja |
| F08 | AK8 | Nur eigene offene Reservation stornierbar. | Z10, Z12 | Ja |
| F09 | AK13/16 | Ausgabe/Rücknahme nur durch Freiwillige. | Z5 | Ja |
| F10 | AK16 | Zustand aus drei erlaubten Werten speichern. | Z6 | Ja |
| F11 | AK17/18 | Beschädigte/unvollständige Werkzeuge bis Freigabe nicht reservieren/ausgeben. | Z6 | Ja |
| F12 | AK10 | Telefonnummer nur Freiwilligen anzeigen. | Z9 | Ja |
| F13 | AK16 (Erweiterung) | Nach zwei verspäteten Rückgaben sechs Monate sperren. | Z11 | Nein: Verwaltungsaufwand |
| F14 | AK6 (Erweiterung) | E-Mail vor Rückgabetermin. | Z13 | Nein: geringe Priorität |
| F15 | AK2/10/15 | Oberfläche bei 360 px ohne horizontales Scrollen. | Z5, Z14 | Ja, nichtfunktional |
| F16 | AK3 | Browser meldet Dauer >7 Tage direkt. | Z2, Z14 | Ja |
| F17 | AK10a | Einführung nur durch Freiwillige erfassen. | Z7 | Ja |

## A3 – Risiken
ETW und Ausmass 1 (tief) bis 5 (hoch). Funktional = Produkt. Sicherheit 1–5 separat.

| ID | ETW | Ausmass | R | Folge / konkrete Bedrohung | S |
|---|---:|---:|---:|---|---:|
| F01 | 3 | 3 | 9 | Falsche Verfügbarkeit; manipulierte Suchparameter. | 2 |
| F02 | 3 | 3 | 9 | Zu lange Ausleihe; Mitglied ändert POST-Datum. | 3 |
| F03 | 4 | 4 | 16 | Werkzeuge blockiert; Mitglied sendet parallele POSTs. | 4 |
| F04 | 3 | 3 | 9 | Depot geschlossen; Mitglied sendet falschen Termin. | 3 |
| F05 | 5 | 4 | 20 | Doppelbuchung; zwei Mitglieder senden gleichzeitig POSTs. | 5 |
| F06 | 3 | 5 | 15 | Verletzungsgefahr; Mitglied umgeht Einführung per POST. | 5 |
| F07 | 3 | 4 | 12 | Kaution fehlt; Mitglied versucht Kautionsstatus zu ändern. | 4 |
| F08 | 4 | 4 | 16 | Fremde Reservation verloren; Mitglied ändert URL-ID. | 5 |
| F09 | 3 | 5 | 15 | Falscher Bestand; Mitglied ruft Depot-POST direkt auf. | 5 |
| F10 | 3 | 4 | 12 | Zustand falsch; Freiwilliger sendet ungültigen Zustand. | 3 |
| F11 | 4 | 5 | 20 | Defekt erneut verliehen; Mitglied sendet gesperrte Werkzeug-ID. | 5 |
| F12 | 3 | 3 | 9 | Datenschutz; Mitglied liest fremde Telefonnummer per URL. | 5 |
| F13 | 2 | 3 | 6 | Verspätungen folgenlos; Mitglied manipuliert Historie. | 3 |
| F14 | 2 | 2 | 4 | Termin vergessen; Benutzer löst unerwünschte Mails aus. | 2 |
| F15 | 4 | 3 | 12 | Bedienfehler; keine wesentliche direkte Angriffsfläche. | 1 |
| F16 | 3 | 2 | 6 | Fehler erst nach POST; Mitglied deaktiviert JavaScript. | 2 |
| F17 | 3 | 5 | 15 | Verletzungsgefahr; Mitglied versucht eigene Einführung einzutragen. | 5 |

## A4 – Portfolio
![Risikoportfolio](diagramme/portfolio.svg)
Grenze funktional 13, Sicherheit 3. Oben rechts: F03, F05, F06, F08, F09, F11, F17 – priorisieren, je mindestens zwei Tests. Oben links: F02, F04, F07, F10, F12, F13 – Sicherheitsprüfungen. Unten links: F01, F14, F15, F16 – einfache Funktionsprüfungen. Unten rechts: keine – andernfalls Funktions-/Grenzwerttests. F13/F14 ausserhalb MVP.

## A5 – Zuordnung
| ID | Core | Client-Funktion | Server | Grund |
|---|---|---|---|---|
| F01 | | | X | Datenbank bestimmt Verfügbarkeit. |
| F02 | | | X | POST kann manipuliert werden. |
| F03 | | | X | Alle Reservationen zentral zählen. |
| F04 | | | X | Termine auch ohne Browserprüfung kontrollieren. |
| F05 | | | X | Zentral und atomar prüfen/speichern. |
| F06 | | | X | Einführung aus gespeicherten Daten. |
| F07 | | | X | Kautionsstatus vor Mitgliedern schützen. |
| F08 | | | X | Eigentümer anhand Session prüfen. |
| F09 | | | X | Gruppe serverseitig prüfen. |
| F10 | | | X | Nur erlaubte Werte speichern. |
| F11 | | | X | Sperrstatus aus Datenbank erzwingen. |
| F12 | | | X | Telefonnummer nicht an Mitglieder übertragen. |
| F13 | | | X | Sperrzeit zentral verwalten. |
| F14 | | | X | Mail unabhängig vom Browser. |
| F15 | X | | | HTML/CSS für mobile Darstellung. |
| F16 | | X | | JavaScript für sofortige Rückmeldung. |
| F17 | | | X | Nur Freiwillige dürfen Einführung erfassen. |
