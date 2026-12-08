# Diagramme zur Analyse

## A1 - Prozessdarstellung

Die vollständige BPMN-nahe Grafik ist in [`assets/bpmn_prozess.png`](assets/bpmn_prozess.png) eingebettet. Die folgende Mermaid-Fassung macht den Ablauf direkt im Markdown nachvollziehbar.

```mermaid
flowchart LR
    subgraph M[Mitglied]
        START((Start)) --> AK1[AK1 Werkzeug suchen]
        AK3[AK3 Daten eingeben]
        REJ((Ablehnung mit Grund))
    end

    subgraph T[ToolBox - System]
        AK2[AK2 Katalog und Verfügbarkeit]
        AK4[AK4 Regeln prüfen]
        G1{gültig?}
        AK5[AK5 Reservation speichern]
        G2{Storno?}
        AK6[AK6 eigene Reservation stornieren]
        AK12[AK12 Verspätung prüfen]
        AK11A[AK11a verfügbar setzen]
        AK11B[AK11b Werkzeug sperren]
        ENDE1((Ende))
        ENDE2((Ende))
    end

    subgraph F[Freiwillige]
        AK7[AK7 Reservation und Kaution prüfen]
        AK8[AK8 Werkzeug ausgeben]
        AK9[AK9 Rücknahme öffnen]
        AK10[AK10 Zustand prüfen]
        G3{Zustand?}
    end

    AK1 --> AK2 --> AK3 --> AK4 --> G1
    G1 -- nein --> REJ
    G1 -- ja --> AK5 --> G2
    G2 -- ja --> AK6 --> ENDE1
    G2 -- nein --> AK7 --> AK8 --> AK9 --> AK10 --> G3
    G3 -- in Ordnung --> AK11A --> AK12 --> ENDE2
    G3 -- beschädigt oder unvollständig --> AK11B --> AK12
```

![BPMN-nahe Prozessdarstellung mit drei Lanes](assets/bpmn_prozess.png)

## A4 - Risiko-Portfolio

Die Grafik verwendet funktionales Risiko auf der x-Achse und Sicherheitsrisiko auf der y-Achse. Die Schwellen liegen bei 15 beziehungsweise 4.

![Risiko-Portfolio F01 bis F14](assets/risiko_portfolio.png)

| Quadrant | Anforderungen |
|---|---|
| Q1 Basis | F01, F04, F07, F10, F11, F13, F14 |
| Q2 Funktionskritisch | F03, F05 |
| Q3 Sicherheitskritisch | F12 |
| Q4 Höchste Priorität | F02, F06, F08, F09 |
