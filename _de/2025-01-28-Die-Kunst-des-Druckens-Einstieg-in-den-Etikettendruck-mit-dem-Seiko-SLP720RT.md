---
title: "Etikettendruck mit dem Seiko SLP720RT und Peakboard"
description: "Etikettendruck mit Peakboard: Wir schicken Druckaufträge mit der POS-Printer-Erweiterung direkt per TCP/IP an einen Seiko SLP720RT, schneller als jeder Treiber."
date: 2025-01-28 02:00:00 +0200
en_url: /hardware/printing/seiko-slp720rt/
tags: hardware printing
image: /assets/2025-01-28/title.png
image_header: /assets/2025-01-28/title_landscape.png
read_more_links:
  - name: Artikel rund um Drucken
    url: /de/hardware/drucker/
  - name: POS-Printer-Extension von Peakboard (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter
  - name: ZPL-Online-Designer (Englisch)
    url: https://labelary.com/viewer.html
  - name: Produktseite Seiko SLP720RT
    url: https://seiko-instruments.de/de/produkt/slp720rt/
downloads:
  - name: ESCPOSPrinter.pbmx
    url: /assets/2025-01-28/ESCPOSPrinter.pbmx
redirect_from:
  - /de/Die-Kunst-des-Druckens-Einstieg-in-den-Etikettendruck-mit-dem-Seiko-SLP720RT.html
permalink: /de/hardware/drucker/seiko-slp720rt/
---
Für den Etikettendruck schickt eine Peakboard-Anwendung ihre Druckaufträge direkt per TCP/IP an den Drucker statt über einen Windows-Treiber, damit die Reaktion schnell bleibt. Im ersten Artikel unserer [Druck](/de/hardware/drucker/)-Reihe verbinden wir den Etikettendrucker Seiko SLP720RT mit der POS-Printer-Erweiterung und drucken Etiketten mit ihren vereinfachten Befehlen.

In industriellen Anwendungen sind Peakboard Boxen häufig mit anderen Geräten verbunden. Das gilt für große Fertigungsmaschinen und Förderanlagen, aber auch für kleinere Geräte wie Drucker. Wir haben bereits gezeigt, wie sich Peakboard mit [E-Ink-Displays](/de/sap/woutex/) einsetzen lässt, doch in modernen Logistikprozessen finden sich nach wie vor oft gedruckte Anhänger, Papiere und Etiketten. Im heutigen Artikel geht es darum, wie wir einen Etikettendrucker in Peakboard einbinden.

Für unser Beispiel verwenden wir einen SLP720RT-Drucker von Seiko. Peakboard basiert auf Microsoft Windows, daher läge es nahe, für die Kommunikation mit dem Drucker einen Windows-Treiber zu verwenden. Das tun wir aber aus Performancegründen nicht. Reaktionsschnelligkeit ist bei jeder Mensch-Maschine-Interaktion entscheidend. Unsere Peakboard-Anwendung kommuniziert daher direkt über eine TCP/IP-Verbindung mit dem Drucker. Das ist mit Abstand der schnellste Kommunikationsweg.

In der modernen Welt des Etikettendrucks sind zwei Protokolle verbreitet: ZPL (Zebra Programming Language) und ESC/POS (Epson Standard Code for Point of Sale). In unserem Beispiel verwenden wir höherwertige Befehle, die von der POS-Datenquellen-Extension bereitgestellt werden und ESC/POS-Befehle kapseln.

## Die Extension

Um es so einfach wie möglich zu machen, verwenden wir eine Peakboard-Extension namens "POS Printer". Mehr Informationen zu dieser Extension gibt es im [POS-Printer-GitHub](https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter) oder auf der [Seite der POS-Printer-Extension](https://templates.peakboard.com/extensions/POSPrinter/index).

![Peakboard-Dialog Add data source im Bereich Extensions mit der Erweiterung POS Printer neben Wheel.me und ChatGPT API](/assets/2025-01-28/010.png)

In der Datenquelle tragen wir die IP-Adresse und den Port ein, auf dem der Drucker lauscht. Unser Seiko-Drucker bietet keine Weboberfläche zur Konfiguration. Deshalb schauen wir im Handbuch nach, wie die Netzwerkkonfiguration aussieht.

![Peakboard-Datenquelle POS Printer MyPrinter mit IP 192.168.0.122 und Port 9100 für den Seiko SLP720RT und Dummy-Vorschau](/assets/2025-01-28/020.png)

## Die Peakboard-Anwendung vorbereiten

Die eigentliche Peakboard-Anwendung ist recht einfach. Neben der Datenquelle für die Druckerverbindung fügen wir drei Comboboxen hinzu. Damit kann der Benutzer das Produkt, die Größe und die Extra-Zutat (Topping) auswählen, die auf das Etikett gedruckt werden.

Unsere Beispielanwendung ist für ein Café gedacht, in dem eine Bestellung aufgenommen und anschließend ein Etikett mit allen Details zur Bestellung gedruckt wird. Die Optionen der drei Comboboxen stammen aus drei Variablenlisten mit den Produkten, Größen und Extras. Die eigentliche Magie passiert hinter dem Button.

![Peakboard Designer mit Bildschirm Starpeak Coffee Label Printing, Comboboxen Product, Size und Addition und Button Print It](/assets/2025-01-28/030.png)

## Das Skript erstellen

Die Drucker-Datenquelle stellt eine einzige Funktion bereit, die den Druckvorgang auslöst. Die Funktion erhält einen String, der das Etikett beschreibt.

ESC/POS ist ein Protokoll, das üblicherweise aus Literalen und HEX-Befehlen für die Formatierung besteht. Mehr Informationen dazu gibt es in der [ESC/POS-Befehlsreferenz](https://download4.epson.biz/sec_pubs/pos/reference_en/escpos/index.html). Um es Peakboard-Anwendern leichter zu machen, bietet die POS-Printer-Datenquelle einfachere Befehle, die in ESC/POS übersetzt werden. Mehr dazu in den [Befehlen der Extension](https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter).

Es ist zwar möglich, die einfachen Befehle mit ESC/POS-Befehlen zu mischen, in unserem Beispiel verwenden wir aber nur die einfachen Befehle. Die ESC/POS-Befehle heben wir uns für einen späteren Artikel auf. In unserem Beispiel verwenden wir folgenden Befehlsstring:

{% highlight text %}
~(CentralAlign)~~(Image:Starpeak_small.png)~
~(Style:DoubleHeight,DoubleWidth)~~(LeftAlign)~Caramel Macchiato

Size: Large
~(Style:Bold)~
Additions: Cream
~(FullCutAfterFeed:2)~
{% endhighlight %}

Im Einzelnen:

1. Die erste Zeile druckt das Logo des Cafés. Es ist ein einfaches PNG-Bild (weniger als 300 px breit), das wir dem Peakboard-Projekt als lokale Ressource hinzugefügt haben. Das vorangestellte `~(CentralAlign)~` zentriert das Bild.
2. Danach folgen drei Textteile: das Produkt, die Größe und das Extra.
3. Zum Schluss steht ein Befehl, der das Papier abschneidet.

Das gesamte Etikett wird mit der High-Level-Sprache der POS-Printer-Extension erstellt. Reines ESC/POS verwenden wir nicht.

## Der Code

Der folgende Screenshot zeigt die Building Blocks, die den Befehl verschicken. Mit dem Block zum Ersetzen von Platzhaltern ersetzen wir die drei Literale in unserem Befehlsstring durch dynamische Werte aus der Benutzereingabe.

![Peakboard-Baustein ruft die Druckfunktion von MyPrinter mit Etikettenvorlage und Platzhaltern Product, Size und Addition auf](/assets/2025-01-28/040.png)

Für LUA-Fans hier der entsprechende LUA-Code:

{% highlight lua %}
local _ = data.MyPrinter.print(string.gsubph([[~(CentralAlign)~~(Image:Starpeak_small.png)~
~(Style:DoubleHeight,DoubleWidth)~~(LeftAlign)~#[Product]#

Size: #[Size]#
~(Style:Bold)~
Additions: #[Addition]#
~(FullCutAfterFeed:2)~]], 
  { Product = screens['Screen1'].cmbProduct.selectedvalue, 
  Size = screens['Screen1'].cmdSize.selectedvalue, 
  Addition = screens['Screen1'].cmdAddition.selectedvalue })
, nil)
{% endhighlight %}

## Ergebnis

Dieses Video zeigt das Endergebnis in Aktion. Beeindruckend ist, dass der Druck nahezu sofort startet.

{% include youtube.html id="HN0ELN8tp0w" %}
