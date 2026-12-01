# ToolBox – KI-Referenzimplementierung

Lokales Django-5.2-LTS-Lernprojekt (Python 3.10+), SQLite, keine weiteren Dienste. Nicht für öffentliche Produktion. F13/F14 bewusst nicht umgesetzt. Die Dokumentation ist eine KI-Referenz, kein Nachweis einer selbst erstellten Analyse oder durchgeführter persönlicher Arbeit.

## Start unter Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed
.\.venv\Scripts\python.exe manage.py runserver
```

Browser: http://127.0.0.1:8000/ . Demo-Passwort aller Konten: `ToolBoxDemo2026!` (nur lokal!). `mitglied1` hat die Einführung, `mitglied2`, `mitglied3` nicht; `freiwillig1` verwaltet das Depot. Seed verändert bestehende Passwörter nicht.

Im Katalog einen kommenden Samstag und den darauffolgenden Samstag jeweils 09–12 Uhr wählen. Ausgabe ist erst am vereinbarten Samstag möglich. Rücknahmen sind auch ausserhalb des Fensters erfassbar, damit verspätete tatsächliche Rückgaben nicht verloren gehen. Tests simulieren den Zeitpunkt, ändern nicht die Systemuhr.

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test -v 2
```

## Grenzen

Django war in der Erstellungsumgebung nicht installierbar; Python-Syntax geprüft, Django-Laufzeit und Browser nicht bestätigt. SQLite IMMEDIATE serialisiert Schreibtransaktionen; Paralleltest auf echter Dateidatenbank bleibt offen. Sieben Kalendertage sind eine Annahme. Z11/Z13 nicht implementiert. Keine öffentliche Bereitstellung, kein Produktions-Secret, keine echten Personendaten.
