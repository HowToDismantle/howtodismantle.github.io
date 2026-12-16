---
title: "Bixolon SRP-Q300 mit ESC/POS-Befehlen und Tabellen ansteuern"
description: "Der Bixolon SRP-Q300 ist ein 80-mm-Bondrucker. Wir drucken Belege mit Tabellen aus Peakboard und senden reine ESC/POS-Befehle, wo es keinen einfachen gibt."
date: 2025-03-17 02:00:00 +0200
en_url: /hardware/printing/bixolon-srp-q300-esc-pos/
tags: hardware printing
image: /assets/2025-03-17/title.png
image_header: /assets/2025-03-17/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Drucken
    url: /de/hardware/drucker/
  - name: POS-Printer-Extension von Peakboard (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter
  - name: Bixolon SRP-Q300 Serie (Englisch)
    url: https://www.bixolon.com/product_view.php?idx=191
  - name: Bixolon-Benutzerhandbuch (Englisch)
    url: https://www.bixolon.com/_upload/manual/Manual_User_SRP-Q300302_ENG_V2.00.pdf
downloads:
  - name: ESCPOSPrinter.pbmx
    url: /assets/2025-03-17/ESCPOSPrinter.pbmx
redirect_from:
  - /de/Die-Kunst-des-Druckens-Bondrucker-der-Bixolon-SRP-Q300-Serie-mit-erweiterten-ESCPOS-Befehlen-und-Tabellen-meistern.html
permalink: /de/hardware/drucker/bixolon-srp-q300-esc-pos/
---
ESC/POS ist die Befehlssprache von Bondruckern, und Peakboard sendet sie entweder als vereinfachte Befehle der POS-Printer-Erweiterung oder als reine ESC/POS-Codes. In diesem Artikel unserer [Druck](/de/hardware/drucker/)-Reihe drucken wir Kassenbons mit Tabellen auf einem Bixolon SRP-Q300 mit 80 mm Papierbreite und ergänzen reine ESC/POS-Befehle, wo es keinen vereinfachten gibt.

Vor ein paar Wochen ging es darum, [wie man mit Peakboard druckt](/de/hardware/drucker/seiko-slp720rt/). Wir haben gesehen, wie die POS-Printer-Extension funktioniert und wie sich mit den vereinfachten internen Befehlen ESC/POS-Befehle an den Drucker schicken lassen. In diesem Artikel vertiefen wir das Wissen mit folgenden Themen:

1. Wie der Bixolon-Drucker SRP-Q300 verwendet wird
2. Wie Tabellen gedruckt werden
3. Wie reine ESC/POS-Befehle verwendet werden, wenn ein Befehl nicht als vereinfachter Befehl zur Verfügung steht

## Bixolon SRP-Q300

Der Bixolon SRP-Q300, den wir heute verwenden, ist ein superleichter 80-mm-POS-Drucker. Typischerweise wird er in der Gastronomie eingesetzt, um Kassenbons zu drucken. Im heutigen Beispiel drucken wir damit also Bons für das Café Starpeak.

Der Bixolon-Drucker hat keine Weboberfläche, lässt sich aber bequem über die Funktionstasten konfigurieren. Wie das geht, steht im [Benutzerhandbuch](https://www.bixolon.com/_upload/manual/Manual_User_SRP-Q300302_ENG_V2.00.pdf). Anfangs bezieht der Drucker seine IP-Adresse vom DHCP-Server des Netzwerks. In den meisten Fällen ist daher keine manuelle Konfiguration nötig.

![Bixolon SRP-Q300 als kompakter schwarzer 80-mm-Bondrucker mit Papierklappe vorn, druckt Kassenbons aus Peakboard](/assets/2025-03-17/010.png)

## Eine Tabelle drucken

In unserem [ersten Artikel zum Drucken](/de/hardware/drucker/seiko-slp720rt/) haben wir erklärt, dass es mehrere Wege gibt, Befehle an POS-Drucker zu schicken. Am einfachsten ist Peakboards eigene vereinfachte Markup-Sprache, die automatisch in ESC/POS-Befehle übersetzt wird, bevor sie an den Drucker geht (siehe die [vollständige Befehlsliste](https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter)). Peakboards POS-Markup-Sprache ist deutlich einfacher zu verwenden als die Standard-ESC/POS-Befehle.

Was wir bisher noch nicht gesehen haben, ist das Drucken von Tabellen. Um eine Tabelle zu drucken, betten wir eine HTML-ähnliche Definition in die POS-Befehle ein:

{% highlight text %}
~(PosTable:<CommaSeparatedColumnsWith>:<ActualHTMLStyleTable>)~
{% endhighlight %}

Sehen wir uns ein konkretes Beispiel mit etwas LUA-Code an. Der folgende Code startet den Druckvorgang.

{% highlight lua %}
local table = [[
<tr>
    <th>Item</th>
    <th>Price</th>
    <th>Quantity</th>
</tr>
<tr>
    <td>Apple</td>
    <td>1.20 EUR</td>
    <td>10</td>
</tr>
<tr>
    <td>Banana</td>
    <td>0.99 EUR</td>
    <td>5</td>
</tr>
]]

local _ = data.MyPrinter.print("~(PosTable:20,14,14:" .. table .. ")~~(FullCutAfterFeed:2)~")
{% endhighlight %}

So funktioniert es:
1. Wir bauen die HTML-ähnliche Tabelle auf.
2. Wir rufen die Funktion `print` der Datenquelle auf, die auf der POS-Printer-Extension basiert. Die Druckfunktion erhält zwei Markup-Befehle: einen für die Tabelle mit 3 Spalten und einen für den Papiervorschub und das Abschneiden des Papiers.

So sieht das Ergebnis aus:

![Gedruckter Bon mit dreispaltiger Tabelle Item, Price und Quantity für Apple und Banana, per PosTable aus Peakboard gesendet](/assets/2025-03-17/020.png)

## Reine ESC/POS-Befehle drucken

Nun zu einem völlig anderen Ansatz. Die vordefinierten POS-Markup-Befehle reichen für unser Druckprojekt vielleicht nicht aus, oder wir haben bereits einen ESC/POS-Befehlssatz für ein komplexes Layout, den wir verwenden möchten. In diesem Fall können wir reine ESC/POS-Befehle innerhalb der vereinfachten POS-Markup-Befehle übergeben, und zwar so:

{% highlight text %}
~(PureESCPOS: <MyPureCommands>)~
{% endhighlight %}

Hier ein LUA-Beispiel:

{% highlight lua %}
local ESC = "\x1B"
local LF = "\x0A" 
local INIT = ESC .. "@"
local BOLD_ON = ESC .. "E" .. "\x01"
local BOLD_OFF = ESC .. "E" .. "\x00"
local DOUBLE_SIZE = ESC .. "!" .. "\x38"
local NORMAL_SIZE = ESC .. "!" .. "\x00"
local ALIGN_CENTER = ESC .. "a" .. "\x01"
local ALIGN_LEFT = ESC .. "a" .. "\x00"
local CUT = ESC .. "i"
local FEED_5 = ESC .. "d" .. "\x05"

local receipt = INIT ..
    DOUBLE_SIZE .. "STARPEAK COFFEE" .. LF .. NORMAL_SIZE ..
    "123 Main Street, Los Angeles, CA" .. LF ..
    "Tel: (123) 456-7890" .. LF ..
    "--------------------------------" .. LF ..
    "Date: 02/17/2025  14:30 PM" .. LF ..
    "Order: 00123" .. LF ..
    "--------------------------------" .. LF ..
    BOLD_ON .. "Item           Qty   Price" .. LF .. BOLD_OFF ..
    "Latte         x1   $4.50" .. LF ..
    "Cappuccino    x1   $4.75" .. LF ..
    "Blueberry Muffin x1  $3.25" .. LF ..
    "--------------------------------" .. LF ..
    BOLD_ON .. "Subtotal:           $12.50" .. LF ..
    "Tax (8%):          $1.00" .. LF ..
    "Total:             $13.50" .. LF .. BOLD_OFF ..
    "--------------------------------" .. LF ..
    "Payment: Credit Card" .. LF ..
    "Card #: **** **** **** 1234" .. LF ..
    "Approval: 456789" .. LF ..
    "--------------------------------" .. LF ..
    ALIGN_CENTER ..
    "Thank you for visiting Starpeak!" .. LF ..
    "www.peakboard.com" .. LF ..
    ALIGN_LEFT ..
    FEED_5 ..
    CUT

local _ = data.MyPrinter.print("~(PureESCPOS: " .. receipt .. ")~")
{% endhighlight %}

So funktioniert es:
1. Wir bauen die ESC/POS-Befehle aus reinem Text und Hex-Befehlen auf. Die Hex-Befehle für Zeilenvorschub und andere Formatierungen sind als Konstanten hinterlegt. Das verbessert die Lesbarkeit.
2. Wir umschließen den Befehlsstring mit dem Markup-Befehl `PureESCPOS`.
3. Wir schicken den umschlossenen Befehl an den Drucker.

Hier das Ergebnis auf Papier, das schon ziemlich nah an einen professionellen Bon herankommt:

![Gedruckter Bon von Starpeak Coffee mit Artikeln, Zwischensumme, Steuer und Gesamtbetrag, aus Peakboard per ESC/POS erstellt](/assets/2025-03-17/030.png)

## Ergebnis und Fazit

Neben dem schönen Bixolon-Drucker haben wir gesehen, wie Tabellen gedruckt werden und wie reine ESC/POS-Befehle zum Einsatz kommen. Wann reine ESC/POS-Befehle sinnvoll sind, sollte gut überlegt sein. Reine Befehle sind mühsam zu schreiben und werden schnell kompliziert. Die eingebaute Markup-Sprache ist dagegen einfach zu verwenden, aber unter Umständen eingeschränkt.

{% include youtube.html id="JxS4E6D1dJw" %}
