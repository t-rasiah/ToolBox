# B2 – Prompt-Protokoll (KI-Referenz)

Dokumentiert werden die tatsächlichen Vorgaben dieser Unterhaltung und die Entscheidungen bei der KI-Umsetzung. Die unten stehenden Vorschläge für weitere Prompts sind ausdrücklich **keine bereits gestellten Nutzerprompts**. Persönliche Freigaben müssen vom Studierenden selbst eingetragen werden.

| Nr. | Anf-IDs | Prompt / Vorgabe (gekürzt) | Ergebnis | Entscheid der KI | Begründung |
|---|---|---|---|---|---|
| P1 | F01–F17 | «Wichtig Code bitte alles kommentieren damit man bescheid weiss was alles übernommen wurde und was nicht.» / Teil A als Spezifikation, KISS | Django-Datenmodell, zentrale Geschäftslogik und Vorlagen | übernommen | Nachvollziehbare zentrale Regeln, keine Zusatzdienste. |
| P2 | F03/F05 | Aus Teil A: keine Doppelbuchungen, auch parallele Anfragen berücksichtigen. | SQLite IMMEDIATE plus atomare Prüfung und Speicherung | übernommen, Laufzeitprüfung offen | Eine blosse Vorabfrage ohne Transaktion wäre unzureichend. |
| P3 | F02/F15/F16 | Aus Teil A: einfache Bedienung, Regel im Client und Server. | HTML/CSS, JavaScript und unabhängige Serverprüfung | übernommen | Browser ist keine Sicherheitsgrenze. |
| P4 | F04/F09/F10/F11 | Aus Teil B/C: nachvollziehbare Tests und PDCA. | Erste Referenztests T11/T12 riefen Rücknahme mit echter aktueller Zeit auf, obwohl Ausgabe auf einen zukünftigen Samstag simuliert wurde. | korrigiert durch KI im PDCA | Zeitmodell widersprüchlich; Rücknahme vor Ausgabe muss ausgeschlossen werden. Siehe PDCA.md. |

## Vorschläge für eigene weitere Prompts (noch nicht ausgeführt)

- F03/F05: «Ich bin System Engineer. Erklär mir bitte, wie SQLite verhindert, dass zwei Benutzer gleichzeitig dasselbe Werkzeug reservieren. Zeig mir die Transaktion und wie ich das mit zwei Sessions testen kann.»
- F08/F09/F12: «Prüfe die Zugriffsrechte wie bei einem Security Review. Welche Views sind geschützt, welche HTTP-Methoden sind erlaubt und wo wird die Benutzer-ID geprüft?»
- F02/F16: «Zeig mir die Stelle im JavaScript und die entsprechende Prüfung im Python-Code. Was passiert, wenn ich JavaScript ausschalte?»
- F01–F17: «Erklär mir, wie ich das Projekt auf einem Windows-Rechner neu aufsetze. Keine globale Django-Installation, keine zusätzlichen Server. Welche Dateien muss ich sichern?»
- F11: «Prüfe, ob ein bereits reserviertes Werkzeug nach einer beschädigten Rücknahme noch ausgegeben werden kann. Zeig mir, was in der Datenbank stehen muss.»

Bei eigener Nutzung Datum, tatsächlichen Prompt, Ergebnis und eigenen Entscheid ergänzen. Keine frei erfundenen Interaktionen eintragen.
