# Teil D – Belegbare Reflexionsgrundlage

Die Aufgabenstellung verlangt hier eine persönliche Eigenleistung ohne KI. Deshalb stehen in diesem Dokument nur überprüfbare Beobachtungen aus Code, Tests und PDCA. Die persönliche Bewertung und Formulierung muss vor der Einreichung selbst verfasst werden.

## Frage 1: Wo hat die Analyse die Umsetzung gesteuert?

Belegbare Punkte für die eigene Formulierung:

- F02 führte zur inklusiven Überlappungsbedingung und zur Transaktion mit `select_for_update()`.
- F08 führte zur Trennung zwischen Katalog und Depotansicht; Telefonnummern erscheinen nur im Freiwilligenbereich.
- F09 führte zu Eigentumsprüfung, POST-only und T10/T11.
- F03/F04 führten zu derselben Regel im Browser und auf dem Server.

## Frage 2: Welches Restrisiko bleibt und was wäre der nächste PDCA-Zyklus?

Belegbare Punkte für die eigene Abwägung:

- SQLite serialisiert Schreibzugriffe anders als eine produktive Mehrbenutzerdatenbank. Ein nächster Last- und Parallelitätstest kann zwei echte HTTP-Requests gleichzeitig absenden.
- Der Demo-Stand verwendet lokale Passwörter und einen Entwicklungs-Schlüssel. Für einen produktiven Betrieb wären Umgebungsvariablen, sichere Passwortregeln, HTTPS und Deployment-Härtung nötig.
- E-Mail wird lokal auf die Konsole beziehungsweise im Test in ein In-Memory-Postfach geschrieben. Ein echter Maildienst braucht Monitoring und Fehlerbehandlung.

## Frage 3: Welche Kompetenz war am schwächsten und woran wurde das sichtbar?

Belegbare Punkte für die persönliche Auswahl:

- **Analyse:** F13 beschrieb die Einmaligkeit, aber nicht den technischen Umgang mit unveränderlichen historischen Daten.
- **Umsetzung:** Der erste T18-Lauf zeigte, dass eine kleine Flag-Änderung unbeabsichtigt die gesamte Reservation neu validierte.
- **Test:** Erst der doppelte Command-Lauf machte den Idempotenzfehler sichtbar; ein reiner Statuscode-Test hätte ihn nicht gefunden.

## Hinweis zur Abgabe

Die endgültige Reflexion soll jede der drei Fragen in drei bis fünf eigenen Sätzen beantworten und konkrete Verweise auf F-IDs, T-IDs oder den PDCA-Zyklus enthalten. Diese Datei liefert dafür die überprüfbaren Fakten, nicht die persönliche Selbsteinschätzung.
