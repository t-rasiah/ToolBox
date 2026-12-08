# ToolBox - Analyse-Freeze (Teil A)

Werkzeugausleihe des Quartiervereins Lindenhof

| **Name**    | Rasiah Thines                                            |
|-------------|----------------------------------------------------------|
| **Stand**   | 08.12.2026                                               |
| **Status**  | Analyse-Freeze                                           |
| **Quellen** | Fallstudie Web Engineering «ToolBox»; ToolBox - Fahrplan |

| **Freeze-Regel:** Diese Fassung bildet die Entscheidungen aus Teil A ab. Nach der Abgabe wird sie nicht überschrieben. Spätere Korrekturen werden als Befund im PDCA-Protokoll dokumentiert. |
|----|

# Kurzfassung der Analyse

- Der Kernprozess trennt Mitglied, ToolBox-System und freiwillige Person klar. Der Schadenpfad sperrt das Werkzeug bis zur Freigabe nach Reparatur oder Ergänzung.

- Es wurden 14 prüfbare Anforderungen festgelegt. F12 (Sperre nach Verspätungen) und F13 (E-Mail-Erinnerung) sind bewusst nicht Teil des ersten MVP.

- Die höchsten kombinierten Risiken liegen bei Doppelbuchung, Einführung für Elektrowerkzeuge, Schutz der Telefonnummer und Stornierung fremder Reservationen.

- Verbindliche Geschäftsregeln, Rollenprüfung und Datenschutz werden serverseitig umgesetzt. Die einfache, responsive Bedienung liegt primär im Client-Core.

## Festgelegte Annahmen

| **ID** | **Annahme** |
|----|----|
| A-01 | Start- und Endzeitpunkt gehören zur Reservation. Beide liegen an einem Samstag zwischen 09:00 und 12:00 Uhr. |
| A-02 | Zeiträume werden inklusiv behandelt: Gleichheit an einer Grenze gilt als Belegung, damit Rücknahme und erneute Ausgabe nicht gleichzeitig geplant werden. |
| A-03 | «Gleichzeitig höchstens drei» wird über alle aktiven Reservationen eines Mitglieds geprüft, deren Zeiträume sich überlappen. |
| A-04 | «Beschädigt» und «unvollständig» sperren neue Reservationen. Nur eine freiwillige Person darf den Zustand später wieder freigeben. |
| A-05 | Die Kaution wird nur als Ja/Nein-Information bei der Ausgabe gespeichert; Bargeldbetrag und Zahlungsdetails bleiben ausserhalb des Systems. |

# A1 - Geschäftsprozess

Der Prozess beginnt mit der Suche und endet nach Rücknahme, Zustandsaktualisierung und möglicher Verspätungsprüfung. Die Darstellung ist BPMN-nah: Aufgaben sind den drei Lanes zugeordnet, Gateways sind exklusiv und ihre Ausgänge beschriftet.

![BPMN-nahe Prozessdarstellung mit drei Lanes](assets/bpmn_prozess.png)

*Abbildung 1: Prozess von der Suche bis zur Rücknahme. Rot markiert ist der Pfad, der ein beschädigtes oder unvollständiges Werkzeug sperrt.*

## Aktivitätenverzeichnis

| **Aktivität** | **Lane** | **Inhalt** |
|----|----|----|
| AK1 | Mitglied | Werkzeug suchen und Zeitraum wählen |
| AK2 | ToolBox | Katalog, Zustand und Verfügbarkeit anzeigen |
| AK3 | Mitglied | Reservationsdaten eingeben |
| AK4 | ToolBox | Geschäftsregeln und Berechtigung prüfen |
| AK5 | ToolBox | Reservation speichern und bestätigen |
| AK6 | ToolBox | Eigene Reservation nach Eigentumsprüfung stornieren |
| AK7 | Freiwillige / ToolBox | Reservation aufrufen; Rolle, Telefonnummer und Kaution prüfen |
| AK8 | Freiwillige | Werkzeug ausgeben |
| AK9 | Freiwillige / ToolBox | Rücknahme aufrufen |
| AK10 | Freiwillige | Zustand kontrollieren und erfassen |
| AK11 | ToolBox | Rückgabe speichern und Werkzeugstatus aktualisieren |
| AK12 | ToolBox | Verspätung verbuchen und gegebenenfalls Sperre setzen |

# A2 - Funktionale Anforderungen und MVP-Entscheid

| **Prüfbarkeit:** Jede Formulierung nennt eine beobachtbare Eingabe, Regel oder Berechtigung und ein eindeutiges Ergebnis. Z3 und Z9 sind ausdrücklich enthalten. |
|----|

| **Anf-ID** | **Aktivität** | **Prüfbare Anforderung** | **Quelle** | **Im MVP?** |
|----|----|----|----|----|
| F01 | AK2 | Das System zeigt pro Werkzeug Name, Kategorie, Werkzeugtyp, aktuellen Zustand und die belegten beziehungsweise freien Zeiträume an. Für die Seed-Daten sind mindestens fünf Werkzeuge sichtbar. | Z1, Z4; techn. Rahmen | Ja - gehört zum vorgegebenen Mindestumfang. |
| F02 | AK4/AK5 | Das System lehnt eine Reservation ab, sobald für dasselbe Werkzeug eine nicht stornierte Reservation mit einem inklusiv überlappenden Zeitraum besteht. Bei Ablehnung wird kein Datensatz angelegt. | Z1, Z4 | Ja - verhindert die bekannte Doppelbuchung. |
| F03 | AK4 | Das System akzeptiert höchstens sieben Kalendertage Ausleihdauer. Nach dem Anlegen darf ein Mitglied in keinem Zeitpunkt mehr als drei gleichzeitig aktive Reservationen besitzen. | Z2 | Ja - verbindliche Geschäftsregel. |
| F04 | AK4 | Start und Ende einer Reservation müssen auf einen Samstag fallen und eine Übergabezeit zwischen 09:00 und 12:00 Uhr enthalten. Andere Werte werden mit einer verständlichen Fehlermeldung abgewiesen. | Z3 | Ja - Depot ist nur in diesem Zeitfenster offen. |
| F05 | AK4/AK11 | Werkzeuge mit Zustand «beschädigt» oder «unvollständig» können nicht neu reserviert werden. Die Sperre endet erst, wenn eine freiwillige Person den Zustand nach Reparatur oder Ergänzung wieder auf «in Ordnung» setzt. | Z6 | Ja - Teil der Rücknahme und Verfügbarkeit. |
| F06 | AK4 | Ein Elektrowerkzeug kann nur für ein Mitglied mit gespeicherter Einführung reserviert werden. Eine manipulierte Anfrage ohne Einführung wird serverseitig abgewiesen. | Z7 | Ja - schützt Mitglieder bei gefährlichen Werkzeugen. |
| F07 | AK7/AK8 | Ein Elektrowerkzeug kann nur als «ausgegeben» gespeichert werden, wenn eine freiwillige Person «Kaution vorhanden» bestätigt hat. Es wird nur der Ja/Nein-Status, kein Zahlungsdetail, gespeichert. | Z8 | Ja - nötig für die tatsächliche Ausgabe. |
| F08 | AK7 | Telefonnummern sind ausschliesslich für angemeldete Personen der Gruppe «Freiwillige» sichtbar. In Katalog-, Such-, Detail- und Fehlermeldungen für Mitglieder erscheint keine Telefonnummer. | Z9 | Ja - Datenschutz ist für den Betrieb nötig. |
| F09 | AK6 | Ein Mitglied kann nur eigene, noch nicht ausgegebene Reservationen stornieren. Wird eine fremde Reservations-ID verwendet, erfolgt eine sichere Ablehnung und die Reservation bleibt unverändert. | Z10, Z12 | Ja - Stornierung ist Mindestumfang; Fremdzugriff muss verhindert werden. |
| F10 | AK7-AK9 | Nur Personen der Gruppe «Freiwillige» dürfen Ausgabe und Rücknahme aufrufen oder speichern. Direkte Requests eines Mitglieds werden serverseitig abgewiesen. | Z5; techn. Rahmen | Ja - Rollen sind im Mindestumfang vorgegeben. |
| F11 | AK10/AK11 | Bei jeder Rücknahme muss genau ein Zustand («in Ordnung», «beschädigt», «unvollständig») gespeichert werden, zusammen mit Rückgabezeitpunkt und bearbeitender freiwilliger Person. | Z6 | Ja - Zustandserfassung ist Mindestumfang. |
| F12 | AK12 | Nach der zweiten als verspätet erfassten Rückgabe wird das Mitglied ab diesem Zeitpunkt für sechs Monate gesperrt. Während der Sperre werden neue Reservationen serverseitig abgelehnt. | Z11 | Nein - nicht im Mindestumfang; benötigt zuerst eine belastbare Verspätungs-Historie. |
| F13 | ausserhalb Kernprozess | Das System kann vor einer fälligen Rückgabe eine Erinnerungs-E-Mail genau einmal an das betroffene Mitglied senden; andere Mitglieder erhalten keine Daten zur Reservation. | Z13 | Nein - ausdrücklich als spätere Erweiterung bezeichnet. |
| F14 | AK2-AK11 | Katalog, Reservation, Storno, Ausgabe und Rücknahme sind bei 360 px Breite ohne horizontales Scrollen der Hauptaktionen bedienbar. Alle Eingabefelder haben sichtbare Beschriftungen und Fehlermeldungen nennen die verletzte Regel. | Z5, Z14 | Ja - mobile Nutzung im Depot und einfache Bedienung sind direkt relevant. |

## MVP-Schnitt

**Im MVP enthalten:** F01 bis F11 sowie F14. **Bewusst zurückgestellt:** F12, weil dafür zuerst Verspätungen sauber und nachvollziehbar erfasst werden müssen; F13, weil die E-Mail-Erinnerung laut Interview keine Eile hat. Die Rückstellung ändert nichts an der Risikobewertung: F12 bleibt als sicherheitskritische spätere Anforderung dokumentiert.

# A3 - Risikoanalyse

| **Skalen:** ETW und Ausmass je 1 (niedrig) bis 5 (sehr hoch). Funktionales Risiko = ETW x Ausmass. Sicherheitsrisiko 1 (gering) bis 5 (kritisch). Die Bedrohung nennt jeweils Akteur, Ziel und Vorgehen. |
|----|

| **Anf-ID** | **ETW** | **Ausmass** | **Funkt. Risiko** | **Konkrete Bedrohung: Wer, was, wie?** | **Sich.-Risiko** |
|----|----|----|----|----|----|
| F01 | 3 | 3 | 9 | Eine externe Person könnte wertvolle Werkzeuge auskundschaften, indem sie einen ungeschützten Katalog automatisiert abfragt. | 2 |
| F02 | 4 | 5 | 20 | Ein angemeldetes Mitglied könnte mit zwei parallelen Requests dieselbe freie Zeit mehrfach buchen, wenn Prüfung und Speichern nicht atomar erfolgen. | 4 |
| F03 | 4 | 4 | 16 | Ein Mitglied könnte Formulargrenzen umgehen, indem es acht Tage oder eine vierte gleichzeitig aktive Reservation direkt per POST sendet. | 3 |
| F04 | 3 | 4 | 12 | Ein Mitglied könnte manipulierte Datums- und Zeitwerte senden, um eine Übergabe ausserhalb der Depotöffnung zu erzwingen. | 2 |
| F05 | 3 | 5 | 15 | Ein Mitglied könnte eine Status-URL direkt aufrufen, um ein beschädigtes Werkzeug wieder als verfügbar zu markieren. | 3 |
| F06 | 3 | 5 | 15 | Ein Mitglied ohne Einführung könnte ein Elektrowerkzeug reservieren, indem es ein verstecktes Formularfeld oder die Werkzeug-ID manipuliert. | 4 |
| F07 | 3 | 4 | 12 | Ein unberechtigtes Mitglied könnte den Ausgabe-Endpunkt direkt aufrufen und «Kaution vorhanden» vortäuschen. | 3 |
| F08 | 3 | 5 | 15 | Ein Mitglied könnte fremde Telefonnummern abrufen, indem es IDs in Detail-URLs verändert oder eine Listen-API direkt abfragt. | 5 |
| F09 | 4 | 5 | 20 | Ein Mitglied könnte eine fremde Reservation löschen, indem es die Reservations-ID in der Storno-URL ersetzt. | 5 |
| F10 | 3 | 4 | 12 | Ein Mitglied könnte Ausgabe oder Rücknahme fälschen, indem es die Freiwilligen-URL oder den zugehörigen POST-Endpunkt direkt aufruft. | 3 |
| F11 | 3 | 4 | 12 | Eine unberechtigte Person könnte einen Rückgabe-Request fälschen, um einen Schaden zu verbergen oder ein Werkzeug zu sperren. | 3 |
| F12 | 3 | 4 | 12 | Ein gesperrtes Mitglied könnte trotzdem reservieren, indem es die Clientanzeige umgeht und den Reservations-Endpunkt direkt aufruft. | 4 |
| F13 | 2 | 2 | 4 | Ein Angreifer könnte den Erinnerungs-Endpunkt für Spam oder zur Ermittlung gültiger E-Mail-Adressen missbrauchen. | 2 |
| F14 | 4 | 3 | 12 | Ein Angreifer könnte sehr lange, nicht begrenzte Texte einschleusen und damit die mobile Darstellung unbrauchbar machen; das setzt jedoch eine weitere Eingabeschwachstelle voraus. | 1 |

## Bewertungsschwerpunkte

- F02 und F09 erhalten den höchsten funktionalen Wert 20, weil Doppelbuchungen beziehungsweise fremde Stornierungen den Kernbetrieb direkt stören.

- F08 und F09 erhalten Sicherheitsrisiko 5: Telefonnummern sind personenbezogene Daten, und das Löschen fremder Reservationen wurde bereits als reales Problem beschrieben.

- F06 erhält Sicherheitsrisiko 4, weil eine fehlende Einführung bei Elektrowerkzeugen zu Personenschäden führen kann.

- F12 bleibt trotz «nicht im MVP» sicherheitskritisch. Die spätere Umsetzung muss deshalb serverseitig geplant und mit einem Umgehungstest abgesichert werden.

# A4 - Risiko-Portfolio

Für die Quadranten gilt: funktional hoch ab 15 Punkten; Sicherheitsrisiko hoch ab 4. Die Schwellen trennen die Risiken so, dass die Pflicht-Testkandidaten auf die betrieblich und sicherheitsseitig kritischsten Regeln fokussieren.

![Risiko-Portfolio F01 bis F14](assets/risiko_portfolio.png)

*Abbildung 2: Portfolio mit F01-F14. Pflicht-Testkandidaten im oberen rechten Quadranten: F02, F06, F08 und F09.*

| **Quadrant** | **Anforderungen** | **Folge für Umsetzung und Testtiefe** |
|----|----|----|
| Q1 Basis: niedrig / niedrig | F01, F04, F07, F10, F11, F13, F14 | Normale Umsetzung; mindestens ein positiver Funktionstest. Bei F04 zusätzlich Zeitgrenzen 09:00 und 12:00 prüfen. |
| Q2 Funktionskritisch: hoch / niedrig | F03, F05 | Serverseitig priorisieren; positive, negative und Grenzwerttests für Dauer, Anzahl und Werkzeugzustand. |
| Q3 Sicherheitskritisch: niedrig / hoch | F12 | Berechtigungs- und Umgehungstests vertiefen. Vor späterer Freigabe muss ein gesperrtes Mitglied mit direktem Request getestet werden. |
| Q4 Höchste Priorität: hoch / hoch | F02, F06, F08, F09 | Zuerst serverseitig umsetzen. Pro Anforderung mindestens zwei Tests: positiv plus negativ/Grenzwert; zusätzlich ein manipulierter direkter Request. |

# A5 - Zuordnung zu Systemelementen

| **Prinzip:** Die Tabelle markiert die Hauptverantwortung. Client-Core steht für Struktur, Semantik und Darstellung; Client-Funktionalität für Komfortlogik. Verbindliche Regeln, Berechtigungen, Datenschutz und Datenintegrität liegen auf dem Server. |
|----|

| **Anf-ID** | **Client-Core** | **Client-Funktionalität** | **Server** | **Begründung** |
|----|----|----|----|----|
| F01 |  |  | X | Verfügbarkeit entsteht aus aktuellen Reservations- und Zustandsdaten und muss zentral berechnet werden. (Sich.-Risiko 2) |
| F02 |  |  | X | Doppelbuchung muss auch bei parallelen oder direkt gesendeten Requests verhindert werden. (Sich.-Risiko 4) |
| F03 |  |  | X | Dauer und Anzahl sind verbindliche Geschäftsregeln; Clientprüfungen lassen sich umgehen. (Sich.-Risiko 3) |
| F04 |  |  | X | Der Server muss manipulierte Datums- und Zeitwerte unabhängig vom Browser abweisen. (Sich.-Risiko 2) |
| F05 |  |  | X | Zustand und Reservierbarkeit betreffen Datenintegrität und müssen für alle Clients gleich gelten. (Sich.-Risiko 3) |
| F06 |  |  | X | Die Einführungsberechtigung ist eine Sicherheitsregel und darf nicht aus einem Formularfeld vertraut werden. (Sich.-Risiko 4) |
| F07 |  |  | X | Der Ausgabestatus und die Kautionsbestätigung sind verbindliche Prozessdaten. (Sich.-Risiko 3) |
| F08 |  |  | X | Datenschutz wird durch serverseitige Feld- und Rollenfreigabe durchgesetzt; blosses Ausblenden im Client reicht nicht. (Sich.-Risiko 5) |
| F09 |  |  | X | Eigentumsprüfung und Statusänderung müssen gemeinsam auf dem Server erfolgen. (Sich.-Risiko 5) |
| F10 |  |  | X | Nur der Server kann die Gruppe bei jedem Request verlässlich prüfen. (Sich.-Risiko 3) |
| F11 |  |  | X | Zustand, Zeit und Bearbeiter werden dauerhaft und nachvollziehbar gespeichert. (Sich.-Risiko 3) |
| F12 |  |  | X | Die Sperre muss für jeden Buchungskanal zentral gelten und darf nicht nur angezeigt werden. (Sich.-Risiko 4) |
| F13 |  |  | X | Versand, Empfängerauswahl und Einmaligkeit brauchen zentrale Daten und einen Hintergrundprozess. (Sich.-Risiko 2) |
| F14 | X |  |  | Die Hauptverantwortung liegt bei Struktur, Semantik und responsiver Darstellung; der Server liefert zusätzlich präzise Fehlertexte. (Sich.-Risiko 1) |

## Konsequenz für die Umsetzung

- Clientprüfungen dürfen Fehlbedienungen früh anzeigen, sind aber nie die einzige Kontrolle für F02 bis F13.

- Reservationsprüfung und Speichern werden in einer serverseitigen Transaktion ausgeführt. So bleibt F02 auch bei parallelen Requests wirksam.

- Objekte werden nicht nur über ihre ID geladen: Bei F09 wird zusätzlich der Besitzer geprüft; bei F10 zusätzlich die Gruppe «Freiwillige».

- Für F08 werden Telefonnummern nicht bloss ausgeblendet, sondern für Mitglieder gar nicht erst in Antwortdaten oder Templates übergeben.

- F14 wird im Client-Core umgesetzt, aber serverseitige Fehlermeldungen bleiben nötig, damit direkte Requests dieselben Regeln verständlich zurückmelden.

# Traceability und Freeze-Kontrolle

| **Anf-ID** | **Quelle** | **Aktivität** | **Risiko F/S** | **Quadrant** | **Hauptort** | **MVP** |
|----|----|----|----|----|----|----|
| F01 | Z1, Z4; techn. Rahmen | AK2 | 9 / 2 | Q1 | Server | ja |
| F02 | Z1, Z4 | AK4/AK5 | 20 / 4 | Q4 | Server | ja |
| F03 | Z2 | AK4 | 16 / 3 | Q2 | Server | ja |
| F04 | Z3 | AK4 | 12 / 2 | Q1 | Server | ja |
| F05 | Z6 | AK4/AK11 | 15 / 3 | Q2 | Server | ja |
| F06 | Z7 | AK4 | 15 / 4 | Q4 | Server | ja |
| F07 | Z8 | AK7/AK8 | 12 / 3 | Q1 | Server | ja |
| F08 | Z9 | AK7 | 15 / 5 | Q4 | Server | ja |
| F09 | Z10, Z12 | AK6 | 20 / 5 | Q4 | Server | ja |
| F10 | Z5; techn. Rahmen | AK7-AK9 | 12 / 3 | Q1 | Server | ja |
| F11 | Z6 | AK10/AK11 | 12 / 3 | Q1 | Server | ja |
| F12 | Z11 | AK12 | 12 / 4 | Q3 | Server | nein |
| F13 | Z13 | ausserhalb Kernprozess | 4 / 2 | Q1 | Server | nein |
| F14 | Z5, Z14 | AK2-AK11 | 12 / 1 | Q1 | Client-Core | ja |

## Abschlusskontrolle Teil A

| **Kriterium** | **Nachweis im Dokument** | **Status** |
|----|----|----|
| A1 | Drei Lanes; exklusive Gateways mit beschrifteten Ausgängen; eigener Schadenpfad; Aktivitäten AK1-AK12. | erfüllt |
| A2 | 14 prüfbare Anforderungen mit Quellen und begründetem MVP-Entscheid; Z3 und Z9 enthalten. | erfüllt |
| A3 | Alle Anforderungen mit ETW, Ausmass, Produktwert und konkreter Bedrohung «wer, was, wie». | erfüllt |
| A4 | Vier benannte Quadranten, klare Schwellen und Folgen für Umsetzung und Testtiefe. | erfüllt |
| A5 | Geschäftsregeln, Rollen, Datenschutz und Datenintegrität serverseitig zugeordnet und begründet. | erfüllt |

## Ablage im Repository

| **Zieldatei in diesem Markdown-Repository:** `doku/A_Analyse/01_analyse_freeze.md`. Die ursprüngliche PDF- und DOCX-Fassung wurden inhaltlich abgeglichen und in dieser Markdown-Datei zusammengeführt. |
|----|

```bash
mkdir -p doku/diagramme
cp 01_analyse_freeze.md doku/01_analyse_freeze.md
git add doku/01_analyse_freeze.md doku/diagramme/
git commit -m "A1-A5 Analyse-Freeze dokumentiert"
git tag analyse-freeze
git show --stat analyse-freeze
```

| **Wichtig:** Die eingefrorene Markdown-Datei nach dem Tag nicht ersetzen. Falls sich in Teil B oder C eine Annahme als falsch erweist, wird die Korrektur im PDCA-Protokoll mit Bezug auf Anforderungs-ID und Freeze-Annahme festgehalten. |
|----|
