---
title: "Azure Event Hubs mit Peakboard nutzen"
description: "Azure Event Hubs nimmt Datenströme aus Maschinen auf. Wir richten Event Hubs ein, senden Ereignisse aus einem Hub Flow und empfangen sie in einer Peakboard-App."
date: 2026-01-06 00:00:00 +0200
en_url: /peakboard-hub/hub-flows/azure-event-hub/
tags: hubflows 
image: /assets/2026-01-06/title.png
image_landscape: /assets/2026-01-06/title.png
bg_alternative: true
read_more_links:
  - name: Azure Event Hubs im Überblick (Englisch)
    url: https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about
downloads:
  - name: AzureEventHub.pbmx
    url: /assets/2026-01-06/AzureEventHub.pbmx
  - name: OPCUAToAzureHub.pbfx
    url: /assets/2026-01-06/OPCUAToAzureHub.pbfx
redirect_from:
  - /de/Traumhaft-im-Fluss-Azure-Event-Hub-Daten-in-Peakboard-zum-Leben-erwecken.html
permalink: /de/peakboard-hub/hub-flows/azure-event-hub/
---
Azure Event Hubs ist ein Dienst für große Datenströme wie Maschinentelemetrie, und Peakboard sendet Ereignisse dorthin und empfängt sie mit seiner Event-Hub-Datenquelle. In diesem Artikel richten wir in Azure den Event-Hubs-Namespace und das Speicherkonto ein, senden Ereignisse aus einem Hub Flow und zeigen sie live in einer Peakboard-Anwendung. Weitere Flows liegen in unserem Ordner [Hub Flows](/de/peakboard-hub/hub-flows/).

Azure Event Hubs ist ein Dienst zur Datenaufnahme in Echtzeit mit hohem Durchsatz. Im Grunde handelt es sich um einen großen, skalierbaren Eingangspunkt für gestreamte Daten (z. B. Telemetrie, Logs, Sensordaten, Clickstreams, IoT-Signale).

In Fabrikumgebungen werden Azure Event Hubs häufig genutzt, um Telemetrie- und Sensordaten von Maschinen aufzunehmen. Die Grundlagen von Event Hubs und wie Daten von Publishern zu Consumern gelangen, erklärt Microsoft in seiner [Einführung in Azure Event Hubs](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about).

## Event Hubs und Peakboard
Es gibt zwei Möglichkeiten, Azure Event Hubs mit Peakboard zu nutzen:
1. Ein Peakboard Hub Flow fungiert als **Event-Publisher.** Der Hub Flow streamt Events an einen Azure Event Hub.
2. Eine Peakboard-Anwendung fungiert als **Event-Consumer.** Die Anwendung abonniert bestimmte Events eines Azure Event Hub. Der Azure Event Hub streamt diese Events an die Anwendung.

In diesem Artikel erklären wir, wie beides funktioniert, indem wir einen Hub Flow als Event-Publisher und eine Peakboard-Anwendung als Event-Consumer bauen. Zuerst müssen wir aber auf der Azure-Seite einiges einrichten.

## Event-Hubs-Namespace anlegen

Als Erstes [legen wir einen Event-Hubs-Namespace an](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-create). Ein [Event-Hubs-Namespace](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-features#namespace) ist eine Sammlung aus einer oder mehreren Event-Hub-Instanzen. Der Namespace enthält die eigentliche Event-Hub-Instanz, die wir verwenden werden. So sieht unser Namespace `DismantleEvents` aus:

![Azure-Portal mit Übersicht eines Event-Hubs-Namespace im Tarif Basic und Diagrammen zu Requests und Messages für Peakboard](/assets/2026-01-06/azure-event-hub-namespace-overview.png)

Als Nächstes legen wir eine Zugriffsrichtlinie an, damit sich unsere Peakboard-Anwendung mit dem Event Hub verbinden darf:
1. In der Seitenleiste gehen wir zu *Settings > Shared access policies.* 
1. Wir legen eine neue Zugriffsrichtlinie an und aktivieren die Berechtigung *Manage*.
1. Wir kopieren den Connection String. Unsere Anwendung braucht ihn später.
![Azure-Event-Hub-Richtlinie MyPolicy mit den Claims Manage, Send und Listen und primärer Verbindungszeichenfolge für Peakboard](/assets/2026-01-06/azure-event-hub-access-policy.png)

## Speicherkonto einrichten
Als Nächstes [legen wir ein Azure-Speicherkonto an](https://learn.microsoft.com/en-us/azure/storage/common/storage-account-create?tabs=azure-portal).

Dann gehen wir in der Seitenleiste zu *Security + networking > Access keys* und kopieren den Connection String. Unsere Anwendung braucht ihn später.

Im Speicherkonto legen wir die [Stream-Offsets](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-features#stream-offsets) der Partitionen unseres Event Hub ab. Diese Offsets halten für jede Partition fest, wo das neueste Event liegt.

![Azure-Speicherkonto, Seite Access keys unter Security + networking mit maskiertem Connection string für Peakboard](/assets/2026-01-06/azure-storage-account-connection-string.png)

## Die Demo im Überblick

Damit ist die gesamte Einrichtung auf der Azure-Seite erledigt, und wir können uns der Peakboard-Seite zuwenden. Wir erstellen zwei getrennte Projekte:
1. Einen Hub Flow, der als Event-Publisher fungiert. Dieser Hub Flow abonniert die OPC UA Nodes zweier Lichtschranken. Sobald eine der Lichtschranken ihren Zähler aktualisiert, erhält der Hub Flow den neuen Wert über OPC UA. Anschließend sendet der Hub Flow den aktualisierten Wert an den Azure Event Hub.
1. Eine Peakboard-Anwendung, die als Event-Consumer fungiert. Diese Anwendung abonniert die Lichtschranken-Events des Azure Event Hub. Sie zeigt die Zählerstände auf dem Bildschirm an und aktualisiert sie, sobald der Event Hub ein neues Event sendet.

## Event-Hub-Datenquelle

Für beide Projekte ist der erste Schritt derselbe: eine Event-Hub-Datenquelle anlegen und konfigurieren.

Zur Konfiguration der Datenquelle tragen wir die Connection Strings für den Event Hub und für das Speicherkonto ein. Außerdem geben wir den Namen des Event Hub und den Namen des Speicherkontos an.

![Peakboard-Dialog Edit Event Hub data mit Connection string, Entity path, Storage connection string und Storage container name](/assets/2026-01-06/peakboard-azure-event-hub-data-source-settings.png)

## Einen Event-Publisher erstellen

Jetzt erstellen wir einen Hub Flow, der als Event-Publisher fungiert. Dieser Hub Flow verbindet sich über OPC UA mit zwei Lichtschranken. Sobald eine der Lichtschranken einen neuen Wert sendet, schickt der Hub Flow diesen Wert an unseren Azure Event Hub.

### Die OPC-UA-Datenquelle hinzufügen

Zuerst legen wir eine OPC-UA-Datenquelle an. Wir abonnieren zwei OPC UA Nodes - einen für den Zähler jeder Lichtschranke. Diese Zähler halten fest, wie viele Waren die Lichtschranken passiert haben. Da es zwei Zähler gibt, liefert unsere Datenquelle zwei Spalten - eine pro Zähler.

![Peakboard-Dialog Edit OPC UA data für MyMachine mit Subscriptions auf zwei Lichtschrankenzähler als LB1Count und LB2Count](/assets/2026-01-06/peakboard-opc-ua-light-barrier-data-source.png)

### Das Hub-Flow-Skript erstellen

Der folgende Screenshot zeigt unseren fertigen Hub Flow. Ausgelöst wird der Flow durch die OPC-UA-Datenquelle. Jedes Mal, wenn eine unserer beiden Lichtschranken einen neuen Wert sendet, startet der Flow und ruft die Funktion `SendToAzure` auf.

![Peakboard Hub Flow MyMainFLow mit Trigger After data reload auf der OPC-UA-Quelle MyMachine und Run function SendToAzure](/assets/2026-01-06/peakboard-flow-sendtoazure-overview.png)

### Die Funktion `SendToAzure` erstellen

Im letzten Schritt erstellen wir die Funktion `SendToAzure`, die die aktualisierten Zählerstände an unseren Event Hub sendet.

`SendToAzure` ruft die Funktion `sendevent` auf (eine Funktion, die von der Azure-Event-Hub-Datenquelle bereitgestellt wird). `sendevent` erwartet zwei Parameter:
1. Die zu sendende Nachricht. In unserem Fall ist das ein JSON-String mit den beiden Zählerständen der Lichtschranken.
1. Eine Reihe von Properties mit den Metadaten der Nachricht. Diese Properties lassen sich im Event Hub für Message-Routing oder andere Logik nutzen. Hinweis: Im folgenden Screenshot setzen wir eine Property `SendBy` auf `Peakboard`. Diese Property dient nur der Demonstration und bewirkt eigentlich nichts.

![Peakboard-LUA-Funktion SendToAzure baut eine JSON-Nachricht mit beiden Lichtschrankenwerten und ruft MyEventHub.sendevent auf](/assets/2026-01-06/peakboard-sendtoazure-function-script.png)

Sobald wir unseren Flow in den Peakboard Hub deployen, beginnt er sofort zu arbeiten und sendet alle abonnierten Lichtschrankenwerte an unseren Event Hub.

## Einen Event-Consumer erstellen

Jetzt erstellen wir eine Peakboard-Anwendung, die als Event-Consumer fungiert. Diese Anwendung abonniert die Lichtschranken-Events des Event Hub. Sie zeigt die Zählerstände auf dem Bildschirm an und aktualisiert sie, wenn neue Daten vom Event Hub eintreffen. 

Die Ausgabe der Event-Hub-Datenquelle ist eine Tabelle mit zwei Spalten: `Timestamp` und `Message`. Die maximale Anzahl an Zeilen legt der Parameter `Queue Size` fest. Die Daten lassen sich mit den üblichen Mustern weiterverarbeiten, etwa mit einem Reload-Event oder einem Dataflow.

Alternativ können wir ein spezielles Event nutzen, das für jede eintreffende Nachricht ausgelöst wird. Die Logik wird innerhalb dieses Events mit Building Blocks gebaut. In unserem Beispiel parsen wir die eingehende Nachricht und weisen die Werte der Lichtschranken zwei Text-Controls zu, um sie anzuzeigen.

Dieser Ansatz hält die Consumer-Logik flexibel und offen für künftige Erweiterungen - etwa um auf zusätzliche Properties im Payload des Events zu reagieren.

![Peakboard-Skript für Event-Hub-Nachrichten setzt txtLB1 und txtLB2 über die JSON-Pfade LightBarrier1 und LightBarrier2](/assets/2026-01-06/peakboard-event-hub-message-consumer-script.png)

## Ergebnis

Im folgenden Screenshot ist zu sehen, wie unsere Peakboard-Anwendung aussieht. Die Lichtschranken senden OPC-UA-Nachrichten an den Hub Flow, der sie an den Event Hub weiterleitet, der sie wiederum an die Peakboard-Anwendung weiterreicht. Am Ende zeigt die Anwendung die Rohdaten in einer Tabelle an (über ein Tabellen-Control, das an die Datenquelle gebunden ist), dazu zwei Text-Controls mit den verarbeiteten Werten aus den eingehenden Nachrichten. 

Das Beispiel zeigt auch, wie schnell Produktionsdaten durch mehrere Systeme fließen können, wenn die Verbindungen sauber konfiguriert sind.

![Animierte Peakboard-App mit Tabelle der Event-Hub-Nachrichten nach Zeitstempel und Zählerständen von Lichtschranke 1 und 2](/assets/2026-01-06/result.gif)
