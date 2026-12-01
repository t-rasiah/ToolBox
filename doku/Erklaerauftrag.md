# B3 – Erklärauftrag: technische Lernhilfe

Die folgenden Codeverweise stammen aus der KI-Referenzimplementierung; eine eigene Erklärung ist separat zu formulieren. Die Zeilennummern beziehen sich auf den bereitgestellten Stand.

1. **Doppelbuchung (F05):** `lending/services.py`, Z. 41–48: `start__lt=end, end__gt=start`. Zwei Zeiträume überschneiden sich, wenn der bestehende Start vor dem neuen Ende und das bestehende Ende nach dem neuen Start liegt. Z. 51–62: Prüfung in `reserve()` vor dem Speichern in Z. 71. `@transaction.atomic` und SQLite `transaction_mode=IMMEDIATE` (settings.py) serialisieren Schreibtransaktionen; bei DB-Sperre kein unkontrolliertes Weiterschreiben. Bereits ausgegebene Werkzeuge bleiben bis zur tatsächlichen Rücknahme belegt.
2. **Fremde Storno-URL (F08):** `lending/views.py`, Z. 68–72: `@require_POST` verhindert eine Zustandsänderung durch GET (für angemeldete Mitglieder HTTP 405). Bei direktem POST prüft `lending/services.py`, Z. 74–84, `r.member_id != user.pk`; bei fremder Reservation HTTP 403. Die Datenbank bleibt unverändert. CSRF-Middleware schützt zusätzlich gegen fremd ausgelöste POSTs.
3. **Regel in Client und Server (F02/F16):** `lending/static/lending/period.js`, Z. 7–13, prüft die Dauer und zeigt eine direkte Rückmeldung. `lending/services.py`, Z. 26–34, lehnt unzulässige Dauer bzw. Termine verbindlich ab. JavaScript kann ausgeschaltet oder umgangen werden, daher reicht es als Sicherheitsmassnahme nicht aus.

Selbst prüfen: Testen und die Erklärung anschliessend ohne Vorlage wiedergeben.
