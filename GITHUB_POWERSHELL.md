# Projekt sicher in das bestehende GitHub-Repository übernehmen

Die folgenden Schritte ersetzen nur den Arbeitsbaum. Der Ordner `.git` des bereits geklonten Repositorys bleibt erhalten.

## 1. Bestehenden Stand sichern

```powershell
Set-Location C:\GitHub\ToolBox
git fetch origin
git switch main
git pull --ff-only origin main
git branch backup-vor-django-mvp
```

## 2. Paket entpacken und Inhalte kopieren

Beispiel: Das Paket wurde nach `C:\Downloads\ToolBox_Complete` entpackt.

```powershell
$Quelle = "C:\Downloads\ToolBox_Complete"
$Ziel = "C:\GitHub\ToolBox"

# Gewünschte Bereinigung
Remove-Item "$Ziel\doku\00_Grundlagen" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "$Ziel\doku\D_Reflexion\09_abgabe_checkliste.md" -Force -ErrorAction SilentlyContinue

# Projektdateien kopieren; das vorhandene .git-Verzeichnis bleibt bestehen
Get-ChildItem $Quelle -Force |
  Where-Object { $_.Name -notin @('.git', '.venv', 'db.sqlite3') } |
  Copy-Item -Destination $Ziel -Recurse -Force
```

## 3. Technisch prüfen

```powershell
Set-Location C:\GitHub\ToolBox
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py check
python manage.py test -v 2
git status
git diff --stat
```

Der Testlauf muss `Ran 18 tests` und `OK` melden.

## 4. Commit und Push

```powershell
git add .
git commit -m "feat(F01-F14,C1-C3): vollständigen Django-MVP mit Tests dokumentieren"
git push origin main
```

## 5. Verbindung und Ergebnis prüfen

```powershell
git remote -v
git ls-remote origin HEAD
git status -sb
```

Erwartet wird am Schluss `## main...origin/main` ohne lokale Änderungen.
