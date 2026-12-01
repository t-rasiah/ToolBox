# ToolBox – KI-generiertes Lern-Starterprojekt

Kein vollständiger MVP. Enthält Django-Grundgerüst, Anmeldung, Gruppen, Werkzeugkatalog und Seed-Daten. Reservationen, Verfügbarkeit nach Zeitraum, Einführung, Kaution, Ausgabe und Rücknahme fehlen noch. Die eigene eingefrorene Analyse muss diese Erweiterungen steuern. Nur lokal verwenden; DEBUG und Demo-Passwort sind nicht produktionsgeeignet.

## PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed
.\.venv\Scripts\python.exe manage.py runserver
```
Öffnen: http://127.0.0.1:8000/ . Logins: mitglied1, mitglied2, mitglied3, freiwillig1; initiales lokales Passwort jeweils `ToolBoxDemo2026!`.

Django konnte in der Erstellungsumgebung nicht importiert werden. Start und Migration sind noch lokal zu verifizieren.
