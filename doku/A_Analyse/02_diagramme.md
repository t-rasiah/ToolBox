# Diagramme

## BPMN-nahe Prozessdarstellung

```mermaid
flowchart LR
  subgraph M[Mitglied]
    AK1[AK1 Werkzeug suchen]
    AK3[AK3 Zeitraum wählen]
    AK6[AK6 Eigene Reservation stornieren]
  end
  subgraph S[ToolBox-System]
    AK2[AK2 Katalog und Verfügbarkeit anzeigen]
    AK4[AK4 Regeln und Berechtigungen prüfen]
    G1{verfügbar und Regeln erfüllt?}
    AK5[AK5 Reservation speichern]
    N1[Ablehnung mit Regelhinweis]
    AK9[AK9 Ausgabe speichern]
    AK11[AK11 Rückgabe und Zustand speichern]
    G2{Zustand?}
    SP[Werkzeug sperren]
  end
  subgraph F[Freiwillige Person]
    AK7[AK7 Mitglied, Einführung und Telefon prüfen]
    AK8[AK8 Kaution bestätigen und ausgeben]
    AK10[AK10 Rücknahme kontrollieren]
  end
  AK1 --> AK2 --> AK3 --> AK4 --> G1
  G1 -- ja --> AK5 --> AK7 --> AK8 --> AK9 --> AK10 --> AK11 --> G2
  G1 -- nein --> N1
  AK5 -. bei Bedarf .-> AK6
  G2 -- in Ordnung --> AK2
  G2 -- beschädigt oder unvollständig --> SP
```

## Risiko-Portfolio

```mermaid
quadrantChart
  title Funktionales Risiko und Sicherheitsrisiko
  x-axis tief --> hoch
  y-axis tief --> hoch
  quadrant-1 priorisiert und vertieft testen
  quadrant-2 Sicherheits- und Manipulationstests
  quadrant-3 Grundfunktion testen
  quadrant-4 Geschäftsregeln und Grenzwerte
  F02: [0.95, 0.80]
  F03: [0.75, 0.60]
  F05: [0.70, 0.60]
  F06: [0.70, 0.80]
  F08: [0.70, 1.00]
  F09: [0.95, 1.00]
  F12: [0.55, 0.80]
  F13: [0.15, 0.40]
```
