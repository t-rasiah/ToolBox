# B2 – Prompt-Protokoll

Das Protokoll enthält die tatsächlich gestellten, gekürzten Arbeitsaufträge aus der Projektentstehung. Die Texte wurden für die Tabelle gekürzt; die fachlichen Bezüge und Entscheidungen wurden nicht geändert.

| Nr. | Anf-IDs | Prompt, gekürzt | KI-Ergebnis | Entscheid | Begründung |
|---|---|---|---|---|---|
| P01 | A1–A5 | «Verfasse mir die Arbeit, präzise und detailliert, mit Diagrammen und Tabellen.» | Arbeitsgerüst statt vollständigem Code. | korrigiert | Für B1 fehlte ein lauffähiger MVP. |
| P02 | A1–A5 | «Beginne mit Teil A und erstelle den Analyse-Freeze.» | Anforderungen F01–F14 und Risiken wurden strukturiert. | übernommen und fachlich geprüft | Die IDs steuern die spätere Umsetzung und Tests. |
| P03 | alle | «Ich muss alles im GitHub-Repo haben.» | Repository-Struktur und Git-Schritte. | übernommen | Einheitliche Abgabeform verlangt Code und `/doku`. |
| P04 | Doku | «Alles im MD-Format.» | Dokumente wurden als Markdown vorgesehen. | übernommen | GitHub kann Tabellen, Codeblöcke und Mermaid direkt darstellen. |
| P05 | alle | «Ganzes Repo als Markdown, ausser Code oder Python-Skripts.» | Dokumentationsstruktur A–D. | übernommen | Ausführbarer Code bleibt in den passenden Dateiformaten. |
| P06 | B/C/D | «Bitte Teil B, Teil C und Teil D; viele Prompts erfassen.» | Prompt-, Test- und Reflexionsstruktur. | korrigiert | Vorgeschlagene Testergebnisse waren noch nicht ausgeführt und durften nicht als Nachweis gelten. |
| P07 | B/C/D | «Alles im MD-Format für GitHub-Repo.» | 15 Markdown-Dateien, aber kein vollständiger MVP. | verworfen als Endstand | README des damaligen Repos nannte fehlende Reservation, Verfügbarkeit, Kaution, Ausgabe und Rücknahme. |
| P08 | F01–F14 | «Mache das ganze Django-Projekt, füge Python-Skripts ein, Repo muss Sinn ergeben.» | Vollständige Django-Struktur mit Modellen, Services, Views, Templates und Befehlen. | übernommen | Deckt die fachlichen Anforderungsgruppen ab. |
| P09 | F02/F03/F04 | «Alle offenen Punkte erledigen.» | Geschäftsregeln wurden zentral in `Reservation.clean()` und im Transaktions-Service umgesetzt. | korrigiert | Eine reine Formularprüfung wäre durch direkte POST-Anfragen umgehbar. |
| P10 | F06–F10 | «Rollen, Einführung, Kaution und Datenschutz vollständig machen.» | Gruppenprüfung und getrennte Depotansicht. | übernommen | T07–T12 prüfen die Umgehungsversuche. |
| P11 | C1/C2 | «Tests im Testdokument in der Tabelle erfassen.» | 18 Django-Tests mit T-IDs und tatsächlichen Resultaten. | übernommen nach Ausführung | Resultate stammen aus `python manage.py test -v 2`. |
| P12 | F13/C3 | «Alle Statusangaben abschliessen.» | T18 deckte eine Neuvalidierung beim Erinnerungsflag auf. | korrigiert | Das Flag wird nun gezielt per QuerySet aktualisiert; der wiederholte Test sendet keine zweite Mail. |

## Erkanntes und korrigiertes KI-Ergebnis

Der erste technische Stand war laut damaligem README nur ein Starterprojekt: Reservationen, Zeitraumverfügbarkeit, Einführung, Kaution, Ausgabe und Rücknahme fehlten. Dieser Stand wurde nicht als fertiger MVP akzeptiert. Die fehlenden Funktionen wurden implementiert, mit F-IDs verknüpft und durch T02–T18 geprüft.
