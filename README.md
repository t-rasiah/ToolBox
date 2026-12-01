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

## GitHub: Etappen A bis D

Das ZIP enthält ein lokales Git-Repository (.git) mit bereits erstellten **KI-Referenz-Commits** und vier Etappen-Tags (`teil-a`, `teil-b`, `teil-c`, `teil-d`). Keine persönlichen Arbeitszeiten oder eigenen Commits werden vorgetäuscht. Die erste Basis ist das vorherige Starterprojekt. Die Referenz-Analyse ist nicht der offizielle Freeze.

Bei einem **leeren** privaten GitHub-Repository `t-rasiah/ToolBox`:

```powershell
git remote add origin https://github.com/t-rasiah/ToolBox.git
git branch -m main referenz-komplett
git switch -c main teil-a
git push -u origin main
# Nach eigener Prüfung / eigenem Freeze: Änderungen separat committen.
# Teil B:
git merge --no-edit teil-b
git push
# Teil C:
git merge --no-edit teil-c
git push
# Teil D:
git merge --no-edit teil-d
git push
git push origin --tags
```

Zwischen den Etappen die eigenen zulässigen Ergänzungen mit `git add doku` und `git commit -m "Teil X: eigene Ergänzungen"` festhalten. Nur tatsächlich geänderte Dateien committen. Falls ein Merge-Konflikt auftritt, zuerst `git status` prüfen und den Konflikt bewusst lösen. Bei einem bereits befüllten GitHub-Repo nicht mit `--force` überschreiben.

### Nachweise

`python tools/check_return_logic.py` führt den isolierten T18-Check ohne Django aus (nur Logik, mit Test-Doubles). Die echten Vorher-/Nachher-Ausgaben liegen unter `doku/pruefungen`. Die 19 Django-TestCases sind separat mit `python manage.py test -v 2` auszuführen. 
