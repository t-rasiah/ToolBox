# Teil D – Reflexion: persönlicher Entwurf zur Prüfung

Die Antworten sind Formulierungshilfen auf Grundlage der KI-Referenz und des angegebenen beruflichen Hintergrunds. Sie müssen mit den eigenen tatsächlichen Erfahrungen abgeglichen und in eigenen Worten beantwortet werden. Keine Durchführung oder persönliche Selbsteinschätzung wird als Tatsache unterstellt.

## D1.1 – Einfluss der Analyse

Möglicher Ansatz: Die Anforderungs-IDs F03, F05 und F08 geben die zentralen Regeln für Reservationen und Zugriffsschutz vor. Der Code der Referenz wurde mehrheitlich mit KI erstellt, da ich aus dem System Engineering komme und kein Softwareentwickler bin. Deutsche Kommentare und Anforderungs-IDs helfen mir, die Zusammenhänge zwischen Analyse und Code nachzuvollziehen. **Eigenen konkreten Befund ergänzen:** Wo habe ich selbst eine Entscheidung getroffen, wo habe ich einen KI-Vorschlag übernommen?

## D1.2 – Offenes Risiko

Möglicher Ansatz: Ein offenes Risiko sind parallele Anfragen auf die SQLite-Datenbank (F05/F03). Die Anwendung verwendet zwar eine atomare Transaktion mit IMMEDIATE-Modus, doch ein realer Paralleltest mit getrennten Verbindungen fehlt noch. Ich würde F05 aufgrund des möglichen Schadens weiterhin mit 20/5 bewerten und als nächsten PDCA-Schritt genau diesen Test durchführen. **Eigenen Testbefund und Einschätzung ergänzen.**

## D1.3 – Schwächste Kompetenz

Möglicher Ansatz: Mein beruflicher Hintergrund liegt im System Engineering, nicht in der Softwareentwicklung. Die KI hat deshalb einen grossen Teil des Programmiercodes erstellt. Anhand der Kommentare kann ich nachvollziehen, welche Regeln wo umgesetzt werden. **Selbst beantworten:** War tatsächlich die Umsetzung, Analyse oder der Test am schwierigsten? An welchem konkreten Arbeitsschritt habe ich dies bemerkt, und was möchte ich verbessern?

## D2 – Abgabe

Siehe `Abgabe-Checkliste.md`. Persönliche Angaben, eigener Analyse-Freeze, eigener Erklärauftrag und selbst ausgeführte Tests müssen vor der Abgabe ergänzt bzw. geprüft werden.
