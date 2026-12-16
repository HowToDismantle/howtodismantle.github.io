---
title: "SAP-Kapazitätsdaten mit Hub Flows verteilen (Hub Flows II)"
description: "Viele Peakboard-Apps brauchen dieselben SAP-Daten. Ein Hub Flow holt die Kapazitätsdaten einmal aus SAP in eine Hub-Liste, und alle Apps lesen dort."
date: 2025-08-08 00:00:00 +0000
en_url: /peakboard-hub/hub-flows/sap-capacity-data/
tags: hubflows sap
image: /assets/2025-08-08/title.png
image_header: /assets/2025-08-08/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Hub Flows
    url: /de/peakboard-hub/hub-flows/
downloads:
  - name: SAPWorkplaceCapacityUpload.pbfx
    url: /assets/2025-08-08/SAPWorkplaceCapacityUpload.pbfx
redirect_from:
  - /de/Hub-Flows-II-Nur-Gecachtes-ist-Wahres-Datenverteilung-fuer-SAP-Kapazitaetsdaten.html
permalink: /de/peakboard-hub/hub-flows/sap-kapazitaetsdaten/
---
Wenn viele Peakboard-Anwendungen dieselben SAP-Daten brauchen, kann ein Hub Flow [SAP](/de/sap/) einmal nach Zeitplan abfragen und das Ergebnis in einer Hub-Liste ablegen, sodass die Anwendungen aus dem Hub lesen und SAP einen Aufruf statt Dutzender bekommt. Im zweiten Teil unserer Reihe zu [Hub Flows](/de/peakboard-hub/hub-flows/) bauen wir diesen Zwischenspeicher für SAP-Kapazitätsdaten, stellen ihn bereit und nutzen ihn in einer Anwendung.

Vor Kurzem haben wir eine [Einführung in Peakboard Hub Flows](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) gegeben. Dort haben wir die Grundlagen erklärt: wie Peakboard Hub Flows gebaut, deployt und überwacht werden. In diesem Artikel gehen wir einen Schritt weiter und zeigen ein Praxisszenario, in dem Hub Flows sehr hilfreich sind.

## Das Szenario

Angenommen, in einer Fabrik oder einem Lager läuft eine große Zahl von Peakboard-Instanzen. Jede dieser Instanzen holt sich dieselben (oder ähnliche) Daten aus dem ERP-System. Das können Daten für Ladetore (offene Lieferungen) sein oder andere Daten zur Prozessüberwachung.

Der entscheidende Punkt ist aber: Jede Peakboard-Instanz muss das ERP-System einzeln nach den Daten abfragen, die sie braucht - obwohl alle Instanzen dieselben (oder ähnliche) Daten benötigen.

Es ist keine gute Idee, wenn eine große Zahl von Peakboard-Instanzen, womöglich Hunderte, das ERP-System alle 30 oder 60 Sekunden nach denselben Daten fragt. Das erzeugt eine hohe Last auf dem ERP-System.

Besser ist es, das ERP-System einmal abzufragen und die Daten dann an alle Peakboard-Instanzen zu verteilen - nach dem Hub-and-Spoke-Modell. So reduziert sich die Last auf dem ERP-System auf das absolute Minimum.

Dafür legen wir einen Hub Flow an, der die benötigten Daten aus dem ERP-System abfragt und in einer Hub-Liste speichert. Er wiederholt das alle 90 Sekunden, sodass die Hub-Liste immer aktuell bleibt. Jede Peakboard-Instanz kann sich die benötigten Daten dann asynchron aus der Hub-Liste holen - ohne das ERP-System jemals zu behelligen.

Nachdem die Motivation hinter diesem Beispiel klar ist, sehen wir uns an, wie es tatsächlich gebaut wird.

## Die Daten in SAP zusammenstellen

Zuerst müssen wir die benötigten Daten in unserem ERP-System (SAP) zusammenstellen. In diesem Beispiel brauchen wir Kapazitätsdaten der Arbeitsplätze.

Der wichtigste Weg, an Kapazitätsdaten von Arbeitsplätzen zu kommen, ist die bekannte Transaktion `COOIS`. Wer eine Auffrischung braucht: Wir haben einen [Artikel zu `COOIS`](/de/sap/coois/). Die folgenden Screenshots zeigen das Selektionsbild und die Ausgabe im SAP GUI. Unsere Selektion (Layout und Werk) speichern wir in einer Variante, die wir später verwenden können.

![SAP-GUI-Selektionsbild der COOIS mit Liste Capacities und Produktionswerk 1000, später von Peakboard verwendet](/assets/2025-08-08/010.png)

![SAP-GUI-Ausgabe Order Info System Capacities mit Aufträgen, Vorgängen, Arbeitsplätzen und Rüstzeiten für Peakboard](/assets/2025-08-08/020.png)

## Die Datenquelle anlegen

Als Nächstes wechseln wir in den Peakboard Designer und legen ein neues Hub-Flow-Projekt an. Wir fügen eine SAP-Datenquelle hinzu, mit der wir die Kapazitätsdaten der Arbeitsplätze aus SAP holen.

Mit einer XQL-Anweisung führen wir den Report `PPIO_ENTRY` mit der zuvor gespeicherten Variante aus:
```sql
EXECUTE REPORT 'PPIO_ENTRY' USING 'CAPPERWP'
```

![Peakboard-Dialog Edit SAP data für CapacityPerWorkcenterRaw mit der XQL-Anweisung EXECUTE REPORT PPIO_ENTRY und Vorschau](/assets/2025-08-08/030.png)

Dieser Report liefert uns jeden Vorgang an jedem Arbeitsplatz eines Werks. Allerdings enthält er nur den Namen des Arbeitsplatzes. Wir wollen aber die verständliche Bezeichnung. Um sie zu bekommen, fragen wir den View `CRHD_V1` ab. Er liefert zu jedem Arbeitsplatznamen die Bezeichnungstexte in einer bestimmten Sprache.

![Peakboard-SAP-Datenquelle WorkcenterNames liest CRHD_V1 für Sprache EN und Werk 1000, die Vorschau zeigt ARBPL und KTEXT](/assets/2025-08-08/040.png)

Im nächsten Schritt verknüpfen wir die Ausgabe der Transaktion `COOIS` mit den Bezeichnungstexten. Dafür verwenden wir einen Dataflow. Das Feld, über das verknüpft wird, ist der Name des Arbeitsplatzes.

![Peakboard-Dataflow CapacityPerWorkcenter mit Join-Schritt, der WorkcenterNames über Work_cntr_ und ARBPL verknüpft](/assets/2025-08-08/050.png)

Zum Schluss fügen wir dem Dataflow zwei weitere Schritte hinzu:
1. Die nicht benötigten Spalten entfernen.
2. Die übrigen Spalten umbenennen, damit sie besser lesbar sind.

![Peakboard-Dataflow-Schritt Rename column benennt Oper__Act_ in Operation und Work_cntr_ in Workcenter um](/assets/2025-08-08/060.png)

## Den Hub Flow bauen

Jetzt bauen wir den Hub Flow. Ziel ist es, alle Datenbausteine in der richtigen Reihenfolge zusammenzufügen. Der Flow wird alle 90 Sekunden ausgelöst. Bei jeder Auslösung passiert Folgendes:

1. Die Datenquelle für die Kapazitätswerte ausführen.
1. Die Datenquelle für die verständlichen Bezeichnungen ausführen.
1. Den Dataflow ausführen, der die Daten verknüpft.
1. Die Ausgabe des vorherigen Schritts in eine automatisch angelegte Hub-Liste schreiben. (Wie das funktioniert, haben wir in unserem [vorherigen Artikel](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) erklärt.)

![Peakboard-Hub-Flow UploadCapacity mit Trigger alle 90 Sekunden, drei Load-list-Schritten und Output-Schritt mit Override](/assets/2025-08-08/070.png)

## Deployen und überwachen

Als Nächstes deployen wir unseren Hub Flow. Er wird automatisch alle 90 Sekunden ausgeführt.

![Flows-Seite im Peakboard Hub für UploadCapacity mit 90-Sekunden-Trigger, drei grünen LoadList-Schritten und Output](/assets/2025-08-08/080.png)

Wie zu sehen ist, bleiben die Hub-Listen aktuell:

![Peakboard-Hub-Liste CapacityPerWorkcenter mit Order, Operation, Workcenter, TgtSetup und WorkcenterText, 213 Einträge](/assets/2025-08-08/090.png)

## Die Daten nutzen

Jetzt kann eine Peakboard-Instanz an einem Arbeitsplatz die Daten aus der Hub-Liste abfragen und nach ihrem Arbeitsplatznamen filtern:

![Peakboard-Hub-Listen-Datenquelle MyWorkplaceCapacity mit erweitertem Filter Workcenter gleich 1904 und gefilterter Vorschau](/assets/2025-08-08/100.png)

Auch eine Peakboard-Instanz, auf der ein Dashboard zur Werksüberwachung läuft, kann die Daten aus der Hub-Liste abfragen. Sie braucht dabei nicht jeden einzelnen Vorgang. Deshalb aggregiert sie alle Kapazitätswerte und gruppiert sie nach Arbeitsplatz.

![Peakboard-Dataflow WorkplaceSum mit Aggregate-Schritt, der RemProc zu SumRemProc summiert, gruppiert nach WorkcenterText](/assets/2025-08-08/110.png)

Solange die Rohdaten regelmäßig aktualisiert werden, können alle möglichen Clients sie nutzen und verarbeiten. Das ist der Kern dessen, was wir gebaut haben.

## Ergebnis und Fazit

In diesem Artikel haben wir gezeigt, wie sich mit einer Hub-and-Spoke-Architektur Daten aus einem ERP-System an eine große Zahl von Peakboard-Instanzen verteilen lassen. Dieser Ansatz ist immer dann eine Überlegung wert, wenn ein Quellsystem besonders empfindlich auf wiederholte Last reagiert (wie SAP).
