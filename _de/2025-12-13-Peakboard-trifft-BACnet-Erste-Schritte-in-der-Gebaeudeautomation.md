---
title: "Erste Schritte mit BACnet in Peakboard"
description: "BACnet ist das offene Protokoll der Gebäudeautomation. Wir verbinden Peakboard über die BACnet-Datenquelle mit einem Raumregler, den wir mit YABE simulieren."
date: 2025-12-13 00:00:00 +0000
en_url: /hardware/bacnet/
tags: hardware
image: /assets/2025-12-13/title.png
image_header: /assets/2025-12-13/title.png
bg_alternative: true
read_more_links:
  - name: Yet Another BACnet Explorer (Englisch)
    url: https://sourceforge.net/projects/yetanotherbacnetexplorer/
downloads:
  - name: BACnetTestApp.pbmx
    url: /assets/2025-12-13/BACnetTestApp.pbmx
redirect_from:
  - /de/Peakboard-trifft-BACnet-Erste-Schritte-in-der-Gebaeudeautomation.html
permalink: /de/hardware/bacnet/
---
BACnet (Building Automation and Control Network) ist ein offenes Kommunikationsprotokoll der Gebäudeautomation, über das Heizung, Kühlung, Lüftung und Energiesysteme Daten austauschen, und seit Version 4.1 liest Peakboard es mit einer eigenen BACnet-Datenquelle. In diesem Artikel richten wir mit dem Open-Source-Werkzeug YABE einen simulierten Raumregler ein und verbinden eine Peakboard-Anwendung damit.

Mit Peakboard 4.1 ist die neue BACnet-Datenquelle hinzugekommen! BACnet (Building Automation and Control Network) ist ein offenes Kommunikationsprotokoll für Systeme der Gebäudeautomation. Es ist in großen Gebäuden, Fabriken und intelligenter Infrastruktur weit verbreitet und dient dort der zentralen Überwachung und Steuerung von Energiesystemen. In diesem Artikel sehen wir uns an, wie wir eine Peakboard-Anwendung mit einem BACnet-Gerät verbinden.

## Testumgebung einrichten

Nehmen wir zunächst an, dass wir keinen Zugriff auf ein BACnet-fähiges Gerät haben oder dass die Geräte, auf die wir zugreifen können, nicht für Tests gedacht sind. Wir brauchen also eine BACnet-Testumgebung, in der wir experimentieren können.

Dafür verwenden wir den [Yet Another BACnet Explorer (YABE)](https://sourceforge.net/projects/yetanotherbacnetexplorer/). YABE ist ein Open-Source-Tool, mit dem sich BACnet-Geräte verbinden und erkunden lassen. Außerdem bringt es drei verschiedene Simulatoren mit, die BACnet-Endpunkte zum Testen bereitstellen.

Für unser Beispiel verwenden wir den Simulator für einen Raumregler. Er simuliert eine Heiz- und Kühlanlage. Wir gehen zu *Options > User commands* und starten ihn. Kurz darauf findet YABE das simulierte Gerät automatisch und listet alle seine Eigenschaften im Bereich unten links auf. Einzelne Eigenschaften lassen sich abonnieren, und die abonnierten Eigenschaften lassen sich im Bereich oben in der Mitte verfolgen.

Hier ist links der YABE Explorer und rechts der Simulator zu sehen:
![YABE-Explorer mit Subscription auf Temperature.Indoor des BACnet-Raumregler-Simulators bei 20,7 °C, später in Peakboard](/assets/2025-12-13/bacnet-yabe-room-controller-simulator.png)

## Die Peakboard-Anwendung erstellen

Nachdem unsere Testumgebung steht, erstellen wir die Peakboard-Anwendung!

### Die BACnet-Datenquelle hinzufügen

Zuerst fügen wir eine neue BACnet-Datenquelle hinzu. Diese Datenquelle arbeitet nach dem Publish-Subscribe-Muster. Das bedeutet, dass die Datenquelle das BACnet-Gerät abonniert und darauf wartet, dass das Gerät Daten sendet. Deshalb setzen wir *Reload State* auf *Subscription*.

Der Callback-Port steht standardmäßig auf 47808, und in der Regel gibt es keinen Grund, ihn zu ändern.

Um uns mit unserem BACnet-Gerät zu verbinden, haben wir zwei Möglichkeiten:
1. Wir setzen *Subscriptions* auf *Single Device* und tragen IP-Adresse, Port und BACnet-Geräte-ID unseres BACnet-Geräts von Hand ein.
1. Wir setzen *Subscriptions* auf *Multi Devices* und lassen den Subscriptions-Manager das Netzwerk automatisch durchsuchen. Anschließend wählen wir die Eigenschaften aus, die wir abonnieren wollen.

Die Option *Multi Devices* ist meistens die richtige Wahl (selbst wenn wir nur ein Gerät haben), weil sie einfacher zu bedienen ist. Wir setzen *Subscriptions* also auf *Multi Devices* und klicken auf *Manage subscriptions*. Dann wählen wir alle Eigenschaften unseres simulierten Geräts aus.

![Peakboard Manage subscriptions öffnet den Dialog Select BACnet Type mit RoomController.Simulator und all seinen Eigenschaften](/assets/2025-12-13/peakboard-manage-bacnet-subscriptions.png)

Nachdem die Subscription eingerichtet ist, klicken wir auf den Aktualisieren-Button und prüfen, ob das Vorschaufenster jetzt Daten vom simulierten Gerät enthält:

![Peakboard-Dialog Add BACnet data für MyRoomController mit Subscription Multi Devices und Vorschau von 13 Eigenschaften](/assets/2025-12-13/peakboard-bacnet-data-preview.png)

### Einen Dataflow hinzufügen

Die Ausgabe der Datenquelle hat die Form einer Tabelle, in der die Spalte `ObjectName` den Namen der Eigenschaft enthält. Dabei ist die Reihenfolge der Zeilen zufällig - jedes Mal, wenn das Gerät neue Daten sendet, kann sie sich ändern. `Temperature.Indoor` steht also zum Beispiel jetzt vielleicht in Zeile 2, später aber womöglich in Zeile 6.

Wir können bestimmte Eigenschaften deshalb nicht über die Zeilennummer abrufen. Stattdessen erstellen wir Dataflows, die über die Spalte `ObjectName` nach den gewünschten Eigenschaften filtern. Jeder Dataflow steht für genau eine Eigenschaft.

So sieht der Dataflow für die Innentemperatur aus. Wir filtern auf `ObjectName == Temperature.Indoor`. Außerdem ändern wir den Datentyp der Spalte `Value` auf *Number*, weil wir wissen, dass die Temperatur eine Zahl und kein String ist.

![Peakboard-Dialog Edit dataflow IndoorTemperature mit Filter ObjectName == Temperature.Indoor auf der BACnet-Datenquelle](/assets/2025-12-13/peakboard-dataflow-filter-temperature.png)

Für `Setpoint1` fügen wir einen weiteren Dataflow hinzu. Das ist die Temperatur, auf die der Raum am Gerät eingestellt ist. Wir brauchen sie später noch.


### Die aktuelle Temperatur anzeigen

Damit ist die gesamte Datenverarbeitung erledigt, und es fehlt nur noch das Dashboard. Wir fügen ein Text-Control hinzu, das die aktuelle Temperatur anzeigt, und binden es an unseren Dataflow von vorhin.

![Peakboard-Textcontrol für die Raumtemperatur, in der Eigenschaft Data Text an IndoorTemperature, Value, Zeile 0 gebunden](/assets/2025-12-13/peakboard-control-binding-example.png)

### Auf das BACnet-Gerät schreiben

Als Nächstes erstellen wir einen Button, der die Raumtemperatur auf 15°C setzt. Damit er etwas tut, legen wir ein Building-Blocks-Skript dafür an.

Das Skript nutzt die BACnet-Datenquelle, um einen Befehl zurück an das BACnet-Gerät zu senden. Wir wählen die Eigenschaft, die wir ändern wollen, den Datentyp, die Instanz-ID und den neuen Wert aus. Welcher Datentyp und welche Instanz-ID die richtigen sind, verrät ein Blick in das Vorschaufenster der Datenquelle, denn die Beispieldaten enthalten alle nötigen Informationen.

![Peakboard Building Block für den Button Set to cold schreibt 15 in Analog Value, Instanz 1 der BACnet-Liste MyRoomController](/assets/2025-12-13/peakboard-building-block-write-attribute.png)

Zum Schluss fügen wir einen sehr ähnlichen Button hinzu, der die Temperatur auf 30°C setzt.

## Ergebnis

Das Video zeigt unsere fertige Anwendung in Aktion! Neben den besprochenen Controls listen wir zusätzlich alle Eigenschaften in einem Tabellen-Control auf, um die Rohdaten zu zeigen. Die Werte ändern sich gleichzeitig. Und wenn wir auf die Buttons zum Setzen der Temperatur klicken, passt sich die Temperatur im Simulator rechts entsprechend an.

![Animierte Peakboard-App als Raumregler mit Temperatur, Sollwert, Buttons für kalt und warm und einer BACnet-Rohdatentabelle](/assets/2025-12-13/result.gif)
