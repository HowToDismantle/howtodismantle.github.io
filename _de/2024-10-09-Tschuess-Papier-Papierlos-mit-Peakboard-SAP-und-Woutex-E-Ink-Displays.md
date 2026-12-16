---
title: "Woutex E-Ink-Displays mit SAP-Daten aus Peakboard"
description: "Woutex E-Ink-Displays ersetzen Papieretiketten an Paletten und Lagerplätzen. Wir lesen eine SAP-Auslieferung in Peakboard und senden sie ans Display."
date: 2024-10-09 01:00:00 +0200
en_url: /sap/woutex/
tags: hardware sap
image: /assets/2024-10-09/title.png
read_more_links:
  - name: Woutex Paperless
    url: https://woutex-paperless.de/
downloads:
  - name: WoutexDemoboard.pbmx
    url: /assets/2024-10-09/WoutexDemoboard.pbmx
redirect_from:
  - /de/Tschuess-Papier-Papierlos-mit-Peakboard-SAP-und-Woutex-E-Ink-Displays.html
permalink: /de/sap/woutex/
---

Woutex E-Ink-Displays sind batteriebetriebene Ersatzetiketten für Papier, die nur Strom brauchen, wenn sich ihr Bild ändert, und ihre Inhalte über einen Hub-Server mit JSON-Schnittstelle erhalten. In diesem Artikel lesen wir eine SAP-Auslieferung mit ihrem Kunden in Peakboard und senden die Daten mit der Funktion `ChangeContent` an ein Woutex-Display.

Peakboard-Anwendungen kommen häufig in papierlosen Umgebungen zum Einsatz. Was aber, wenn ein Stück Papier nötig ist, um eine Palette, ein Paket oder einen Lagerplatz zu kennzeichnen? Eine Antwort darauf ist ein papierloses E-Ink-Display.

In diesem Artikel zeigen wir, wie Daten aus einer Peakboard-Anwendung auf ein [Woutex E-Ink-Display](https://woutex-paperless.de/) übertragen werden. Und um das Ganze noch etwas schicker zu machen, verwenden wir keine beliebigen Informationen, sondern eine Auslieferung aus SAP als logische Grundlage für die Anzeige.

![Drei Woutex-E-Ink-Displays mit Messwertdiagramm, Kundenauftragsetikett und Bestandsanzeige, befüllt aus Peakboard](/assets/2024-10-09/010.png)

Die meisten Woutex E-Ink-Displays sind auf geringen Energieverbrauch ausgelegt. Dadurch halten die Batterien im Display jahrelang. Um das zu erreichen, verbraucht das Display nur dann Energie, wenn sich das Bild ändert. Außerdem nutzt das Display kein WLAN, sondern eine energiesparende Funkverbindung zu einer Basisstation bzw. einem zentralen Hub. Dieser Hub ist mit einem regulären Server im Firmennetz verbunden, der JSON/REST-Endpunkte bereitstellt. Über diese Endpunkte wird der Inhalt der Displays angepasst.

## Daten aus SAP holen

Über die [Anbindung an SAP](/de/sap/) haben wir in diesem Blog schon oft geschrieben. Für unser Dashboard lassen wir den Benutzer eine Lieferungsnummer eingeben (zum Beispiel durch Scannen eines Barcodes). Per Knopfdruck werden die Lieferdaten dann aus SAP abgefragt.

![Peakboard-Designer-Bildschirm Woutex Demoboard mit Feld für die Lieferungsnummer, Get-Delivery-Button und Kundenfeldern](/assets/2024-10-09/020.png)

Der folgende LUA-Code holt die Daten aus SAP. Er liest zwei Tabellen:
1. LIKP, die Kopfdaten der Lieferung, mit der eingegebenen Lieferungsnummer.
2. KNA1 mit den Kundenstammdaten, und zwar mit der Kundennummer aus der ersten Tabellenabfrage.

Die resultierenden Spalten wie Kundennummer, Versandstelle, Gewicht und Kundenname werden in die Textfelder auf dem Bildschirm geschrieben. Mehr Details zu Lua und SAP gibt es in unserem Artikel zur [Integration von LUA-Skripten mit SAP](/de/sap/lua-scripting/).

{% highlight lua %}
local vals = {}
local con = connections.getfromid('pryG92a+fHDgAKI6hdZ6DiNGqtw=')

vals.MyVBELN = screens['Screen1'].DeliveryNo.text

con.execute("SELECT KUNNR, BTGEW, VSTEL FROM LIKP INTO @MyLIKP WHERE VBELN = @MyVBELN;", vals)

screens['Screen1'].txtShippingPoint.text = vals.MyLIKP[0].VSTEL
screens['Screen1'].txtWeight.text = vals.MyLIKP[0].BTGEW
screens['Screen1'].txtCustomerNo.text = vals.MyLIKP[0].KUNNR
vals.CustomerNo = vals.MyLIKP[0].KUNNR

con.execute("SELECT NAME1 FROM KNA1 INTO @MyKNA1 WHERE KUNNR = @CustomerNo;", vals)

screens['Screen1'].txtCustomerName.text = vals.MyKNA1[0].NAME1
{% endhighlight %}

## Verbindung zum Woutex-Server

Am einfachsten verbinden wir uns mit dem Woutex-Server über die Woutex-Extension, die im Extension-Dialog verfügbar ist. Wie eine Extension installiert wird, ist in der Dokumentation unter [Manage extensions](https://help.peakboard.com/data_sources/Extension/en-ManageExtension.html) beschrieben.

![Peakboard-Designer-Dialog der Datenquellen-Erweiterungen mit hervorgehobener Woutex-Erweiterung neben ChatGPT API und DB2](/assets/2024-10-09/030.png)

Die Datenquelle ist einfach zu bedienen. Es genügt, die URL des Woutex-Servers und die Zugangsdaten einzutragen. Grundsätzlich muss eine Datenquelle eine Ausgabe liefern, auch wenn wir sie gar nicht brauchen. Deshalb klicken wir auf den Button zum Laden der Daten, um eine Dummy-Spalte zu laden. Andernfalls lässt sich die Datenquelle nicht speichern.

![Peakboard-Woutex-Datenquelle MyWoutexDisplays mit BaseURL, UserName und Password sowie Neu-laden-Knopf für eine Dummy-Spalte](/assets/2024-10-09/040.png)

## Die Woutex-Anbindung bauen

Nachdem die Woutex-Extension installiert und konfiguriert ist, können wir Funktionen verwenden, die Daten an das Display schicken oder das Display zurücksetzen. Der erste Parameter ist immer die Display-ID - eine Nummer, die dem Barcode auf dem Display entspricht.

Um Daten an das Display zu senden, verwenden wir die Funktion `ChangeContent`. Neben der Display-ID übergeben wir einen JSON-String mit den folgenden Feldern:
1. Den Namen des Templates (wie im Backend des Woutex-Servers definiert).
2. Werte für alle Variablen im Template. In unserem Fall sind das Dinge wie Auftragsnummer und Kundennummer.

Hier ein Beispiel für einen JSON-String, den wir senden:

{% highlight json %}
  { "template" : "peakboard-7.5",
         "data":{
             "order-nr": "9273618",
             "customer-nr": "123456789",
             "customer-name": "Customer GmbH",
             "text-1": "Lorem ipsum dolor sit amet",
             "text-2": "consectetur adipiscing elit."
         }
  }
{% endhighlight %}

Damit der JSON-String gut wartbar bleibt, setzen wir Platzhalter in den String und ersetzen sie mit dem Building Block Placeholder Text durch die tatsächlichen Werte. Diese Werte stammen aus den Textfeldern, in denen wir die Daten aus SAP abgelegt haben. Und das war's schon. Mehr als diesen Aufruf braucht es nicht, um ein Template auf das Display zu bringen.

![Peakboard-Bausteine rufen ChangeContent auf MyWoutexDisplays mit einer JSON-Vorlage auf, Platzhalter kommen aus Textfeldern](/assets/2024-10-09/050.png)

Um ein Display zurückzusetzen, verwenden wir die Funktion `ResetContent`:

![Peakboard-Baustein ruft die Woutex-Funktion ResetContent auf der Datenquelle MyWoutexDisplays für eine Display-ID auf](/assets/2024-10-09/060.png)

## Ergebnis

Daten aus SAP zu holen und an ein Woutex E-Ink-Display zu schicken, ist unkompliziert und mit wenigen Schritten erledigt. Zu beachten ist, dass die Übertragung der Daten auf das Display in der Regel zwischen 5 und 20 Sekunden dauert. Der Grund dafür ist, dass die Funkverbindung zur Basisstation darauf ausgelegt ist, so viel Energie wie möglich zu sparen.

![Animiertes Peakboard Woutex Demoboard lädt die SAP-Lieferung 0080016955 und sendet Kunde, Gewicht, Versandstelle ans Display](/assets/2024-10-09/result2.gif)

![E-Ink-Display zeigt Order 0080016955 mit Kundennummer, Gewicht 5.313 kg, Versandstelle 0001 und QR-Code aus Peakboard](/assets/2024-10-09/result.jpg)
