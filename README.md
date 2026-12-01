# ToolBox – Werkzeugausleihe

## 1. Projektübersicht

ToolBox ist eine Web-Applikation zur Verwaltung der Werkzeugausleihe
des Quartiervereins Lindenhof.

Ziel ist es, die bisherige Verwaltung über Excel durch eine zentrale
und einfach bedienbare Web-Applikation abzulösen.

Mitglieder können Werkzeuge reservieren. Die Freiwilligen verwalten
die Ausgabe, Rücknahme und den Zustand der Werkzeuge.

Das Projekt wurde im Rahmen der Fallstudie im Fach Web Engineering erstellt.

---

## 2. Funktionsumfang

### Mitglieder

- Werkzeugkatalog und Verfügbarkeit einsehen
- Werkzeuge reservieren
- Eigene Reservationen einsehen
- Eigene Reservationen stornieren

### Freiwillige

- Reservationen einsehen
- Werkzeuge ausgeben und zurücknehmen
- Werkzeugzustand erfassen
- Beschädigte Werkzeuge sperren
- Einführungen für Elektrowerkzeuge erfassen
- Kautionen bestätigen
- Kontaktdaten der Mitglieder einsehen

---

## 3. Geschäftsregeln

| Geschäftsregel | Beschreibung |
|---|---|
| Ausleihdauer | Maximal 7 Tage |
| Anzahl Werkzeuge | Maximal 3 gleichzeitig |
| Öffnungszeiten | Samstag, 09:00–12:00 Uhr |
| Doppelbuchungen | Nicht zulässig |
| Elektrowerkzeuge | Einführung erforderlich |
| Kaution | CHF 50 bei Elektrowerkzeugen |
| Beschädigte Werkzeuge | Gesperrt bis zur Freigabe |
| Datenschutz | Telefonnummern nur für Freiwillige |
| Stornierung | Nur eigene Reservationen |

---

## 4. Technologien

| Technologie | Verwendung |
|---|---|
| Python | Programmiersprache |
| Django 5.2 LTS | Web-Framework |
| SQLite | Datenbank |
| HTML | Struktur der Benutzeroberfläche |
| CSS | Gestaltung und mobile Darstellung |
| JavaScript | Clientseitige Eingabeprüfung |
| Git | Versionsverwaltung |
| GitHub | Repository |
| Visual Studio Code | Entwicklungsumgebung |
| PowerShell | Installation und Verwaltung |

---

## 5. Systemarchitektur

Die Anwendung basiert auf einer klassischen Client-Server-Architektur.

```text
+-------------------------------------+
|              Benutzer               |
|       Mitglied / Freiwillige        |
+------------------+------------------+
                   |
                   v
+-------------------------------------+
|               Client                |
|                                     |
|  Client-Core: HTML / CSS            |
|  Client-Funktionalität: JavaScript  |
+------------------+------------------+
                   |
               HTTP GET/POST
                   |
                   v
+-------------------------------------+
|            Server (Django)          |
|                                     |
|  URL-Routing                        |
|  Geschäftslogik                     |
|  Authentifizierung                  |
|  Berechtigungen                     |
|  Eingabevalidierung                 |
+------------------+------------------+
                   |
                   v
+-------------------------------------+
|           Datenbank SQLite          |
+-------------------------------------+
```

### Client-Core

Darstellung der Benutzeroberfläche mittels HTML und CSS.

### Client-Funktionalität

Eingabeprüfung und direkte Rückmeldungen mittels JavaScript.

### Server

Verarbeitung der Geschäftslogik, Benutzerberechtigungen und Datenhaltung.

Sicherheitsrelevante Geschäftsregeln werden auf dem Server geprüft.
Die clientseitige Prüfung dient hauptsächlich der Benutzerfreundlichkeit.

---

## 6. Projektstruktur

```text
ToolBox/
|
|-- doku/
|   |-- diagramme/
|   |-- Analyse.md
|   |-- Prompt-Protokoll.md
|   |-- Erklaerauftrag.md
|   |-- Testprotokoll.md
|   |-- PDCA.md
|   |-- Reflexion.md
|   |-- Abgabe-Checkliste.md
|
|-- toolbox/
|   |-- __init__.py
|   |-- settings.py
|   |-- urls.py
|
|-- lending/
|   |-- management/
|   |-- migrations/
|   |-- static/
|   |-- templates/
|   |-- __init__.py
|   |-- admin.py
|   |-- models.py
|   |-- forms.py
|   |-- services.py
|   |-- views.py
|   |-- tests.py
|
|-- tools/
|-- .gitignore
|-- manage.py
|-- requirements.txt
|-- README.md
```

### Beschreibung der wichtigsten Dateien

| Datei | Beschreibung |
|---|---|
| settings.py | Django-Konfiguration |
| urls.py | Zuordnung der URLs |
| models.py | Definition der Datenbankmodelle |
| forms.py | Formularvalidierung |
| services.py | Geschäftslogik und Geschäftsregeln |
| views.py | Verarbeitung der HTTP-Anfragen |
| tests.py | Automatisierte Testfälle |
| admin.py | Django-Administration |
| seed.py | Erstellung der Beispieldaten |
| style.css | Gestaltung der Benutzeroberfläche |
| period.js | Clientseitige Prüfung der Ausleihdauer |
| requirements.txt | Benötigte Python-Pakete |
| manage.py | Verwaltung der Django-Anwendung |

---

## 7. Installation

### 7.1 Voraussetzungen

- Python 3.10 oder neuer
- Git
- Visual Studio Code
- PowerShell

### 7.2 Repository herunterladen

```powershell
git clone https://github.com/t-rasiah/ToolBox.git

cd ToolBox

code .
```

### 7.3 Virtuelle Python-Umgebung erstellen

```powershell
py -m venv .venv
```

### 7.4 Virtuelle Umgebung aktivieren

```powershell
.\.venv\Scripts\Activate.ps1
```

Falls die Ausführung durch die PowerShell Execution Policy
verhindert wird:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

.\.venv\Scripts\Activate.ps1
```

### 7.5 Abhängigkeiten installieren

```powershell
python -m pip install -r requirements.txt
```

### 7.6 Datenbank initialisieren

```powershell
python manage.py migrate
```

### 7.7 Beispieldaten erstellen

```powershell
python manage.py seed
```

### 7.8 Anwendung starten

```powershell
python manage.py runserver
```

Die Anwendung ist anschliessend unter folgender Adresse erreichbar:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

Der Webserver kann mit `Ctrl + C` beendet werden.

---

## 8. Testbenutzer

| Benutzername | Rolle | Einführung |
|---|---|---|
| mitglied1 | Mitglied | Ja |
| mitglied2 | Mitglied | Nein |
| mitglied3 | Mitglied | Nein |
| freiwillig1 | Freiwillige | Nicht relevant |

Passwort für alle Testbenutzer:

`ToolBoxDemo2026!`

Die Benutzerkonten sind ausschliesslich für die lokale
Testumgebung vorgesehen.

---

## 9. Tests

Die automatisierten Tests prüfen die Geschäftsregeln,
Benutzerberechtigungen und Eingabevalidierungen.

Die Testfälle befinden sich in `lending/tests.py`.

### 9.1 Systemprüfung

```powershell
python manage.py check
```

### 9.2 Automatisierte Tests ausführen

```powershell
python manage.py test -v 2
```

### 9.3 Testergebnisse speichern

```powershell
python manage.py test -v 2 2>&1 |
    Tee-Object -FilePath ".\doku\Testergebnis_lokal.txt"
```

Django erstellt für die Tests eine separate Testdatenbank.
Die bestehenden Daten der Anwendung bleiben unverändert.

---

## 10. Projektdokumentation

Die Projektdokumentation befindet sich im Verzeichnis `doku/`.

| Teil | Inhalt | Dokument |
|---|---|---|
| A1–A5 | BPMN, Anforderungen, Risiken und Systemzuordnung | [Analyse](doku/Analyse.md) |
| B1 | Umsetzung der Anwendung | README.md |
| B2 | Prompt-Protokoll | [Prompt-Protokoll](doku/Prompt-Protokoll.md) |
| B3 | Technischer Erklärauftrag | [Erklärauftrag](doku/Erklaerauftrag.md) |
| C1–C2 | Testfälle und automatisierte Tests | [Testprotokoll](doku/Testprotokoll.md) |
| C3 | Kontinuierliche Verbesserung | [PDCA](doku/PDCA.md) |
| D1 | Reflexion | [Reflexion](doku/Reflexion.md) |
| D2 | Abgabekontrolle | [Checkliste](doku/Abgabe-Checkliste.md) |

### Prozessdiagramme

#### Reservation

![BPMN Reservation](doku/diagramme/reservation.svg)

#### Ausgabe und Rücknahme

![BPMN Ausgabe und Rücknahme](doku/diagramme/ausleihe.svg)

#### Risiko-Portfolio

![Risiko-Portfolio](doku/diagramme/portfolio.svg)

---

## 11. Abgrenzung des MVP

Folgende Anforderungen sind nicht Bestandteil der ersten Version:

| Anforderung | Beschreibung | Begründung |
|---|---|---|
| F13 | Automatische Mitgliedersperre | Zusätzlicher Verwaltungsaufwand |
| F14 | Automatische E-Mail-Erinnerungen | Geringere Priorität |

Der Fokus liegt auf der Umsetzung der zentralen Geschäftsprozesse.
Die Anwendung wird nach dem KISS-Prinzip möglichst einfach gehalten.

Parallele Datenbankzugriffe und die produktive Bereitstellung
müssen separat geprüft werden.

---

## 12. Projektinformationen

| Information | Beschreibung |
|---|---|
| Projekt | ToolBox |
| Fach | Web Engineering |
| Schule | TEKO Schweizerische Fachschule |
| Auftrag | Fallstudie / Kompetenznachweis |
| Entwicklungsumgebung | Visual Studio Code |
| Repository | [t-rasiah/ToolBox](https://github.com/t-rasiah/ToolBox) |
| Jahr | 2026 |