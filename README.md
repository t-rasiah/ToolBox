# ToolBox – Werkzeugausleihe des Quartiervereins

Lauffähige Django-Webanwendung für Katalog, Reservation, Storno, Ausgabe und Rücknahme von Werkzeugen. Die Geschäftsregeln werden serverseitig erzwungen; zentrale Regeln werden zusätzlich im Browser erklärt und geprüft.

## Funktionsumfang

- Werkzeugkatalog mit Typ, Zustand und belegten Zeiträumen
- Reservation nur samstags zwischen 09:00 und 12:00 Uhr
- maximale Ausleihdauer von sieben Tagen
- maximal drei gleichzeitig aktive Reservationen pro Mitglied
- atomare Kollisionsprüfung gegen Doppelbuchungen
- Einführungspflicht und Kautionsbestätigung für Elektrowerkzeuge
- Storno ausschliesslich durch die Eigentümerin oder den Eigentümer
- getrennte Rollen `Mitglied` und `Freiwillige`
- Telefonnummern nur im geschützten Depotbereich
- Ausgabe, Rücknahme, Zustands- und Auditdaten
- Sperre für sechs Monate nach der zweiten verspäteten Rückgabe
- einmalige E-Mail-Erinnerung per Management-Command
- responsive Bedienung für Smartphone und Desktop
- 18 automatisierte Tests mit Zuordnung zu Test- und Anforderungs-IDs

## Voraussetzungen

- Python 3.12 oder neuer
- PowerShell, Terminal oder Bash
- Internetzugang nur für die erstmalige Paketinstallation

## Installation unter Windows PowerShell

```powershell
Set-Location C:\GitHub\ToolBox
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py test
python manage.py runserver
```

Danach: <http://127.0.0.1:8000/>

## Installation unter Linux oder macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py test
python manage.py runserver
```

## Demo-Konten

| Rolle | Benutzername | Passwort | Besonderheit |
|---|---|---|---|
| Mitglied | `mitglied1` | `ToolBoxDemo2026!` | Einführung für Elektrowerkzeuge |
| Mitglied | `mitglied2` | `ToolBoxDemo2026!` | keine Einführung |
| Mitglied | `mitglied3` | `ToolBoxDemo2026!` | keine Einführung |
| Freiwillige Person | `freiwillig1` | `ToolBoxDemo2026!` | Depotfunktionen |

Die Daten sind ausschliesslich für die lokale Demonstration. Das Passwort und der lokale Entwicklungs-Schlüssel dürfen nicht produktiv verwendet werden.

## Zusätzliche Befehle

```powershell
# Seed-Daten erneut reproduzierbar herstellen
python manage.py seed

# Erinnerungen für am Folgetag fällige Ausleihen senden
python manage.py send_reminders

# Systemprüfung
python manage.py check

# Tests mit Namen und Detailausgabe
python manage.py test -v 2
```

## Repository-Struktur

```text
ToolBox/
├── manage.py
├── requirements.txt
├── toolbox/                     # Django-Konfiguration
├── lending/                     # Anwendungscode, Templates, CSS, JS, Tests
└── doku/
    ├── A_Analyse/
    ├── B_Implementierung/
    ├── C_Testing/
    └── D_Reflexion/
```

Der nicht benötigte Ordner `doku/00_Grundlagen` und die Datei `doku/D_Reflexion/09_abgabe_checkliste.md` gehören nicht zu dieser Struktur.

## Verifizierter Stand

| Prüfung | Ergebnis |
|---|---|
| `python manage.py check` | bestanden, 0 Beanstandungen |
| `python manage.py migrate` | bestanden |
| `python manage.py seed` | bestanden, 5 Werkzeuge / 3 Mitglieder / 1 freiwillige Person |
| `python manage.py test` | bestanden, 18 von 18 Tests |
| `python manage.py runserver` | gestartet; `/login/` lieferte HTTP 200 |

Details stehen in [`doku/C_Testing/06_testkonzept.md`](doku/C_Testing/06_testkonzept.md).
