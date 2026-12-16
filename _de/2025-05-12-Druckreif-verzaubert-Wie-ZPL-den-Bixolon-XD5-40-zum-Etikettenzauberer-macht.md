---
title: "Etiketten mit ZPL auf dem Bixolon XD5-40 drucken"
description: "ZPL ist die Zebra Programming Language für Etikettendrucker. Wir bauen ein Standard-Versandetikett in ZPL und drucken es aus Peakboard auf einem Bixolon XD5-40."
date: 2025-05-12 02:00:00 +0200
en_url: /hardware/printing/bixolon-xd5-40-zpl/
tags: hardware printing
image: /assets/2025-05-12/title.png
image_header: /assets/2025-05-12/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Drucken
    url: /de/hardware/drucker/
  - name: POS-Printer-Extension von Peakboard (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/POSPrinter
  - name: Bixolon XD5-40 Serie (Englisch)
    url: https://bixoloneu.com/product/xd5-40-series/
  - name: ZPL-Etikettendesigner (Englisch)
    url: https://labelary.com/viewer.html
  - name: Einführung in ZPL (Englisch)
    url: https://labelary.com/zpl.html
downloads:
  - name: ZPLPrinterDemo.pbmx
    url: /assets/2025-05-12/ZPLPrinterDemo.pbmx
redirect_from:
  - /de/Druckreif-verzaubert-Wie-ZPL-den-Bixolon-XD5-40-zum-Etikettenzauberer-macht.html
permalink: /de/hardware/drucker/bixolon-xd5-40-zpl/
---
ZPL (Zebra Programming Language) ist eine Druckersprache von Zebra Technologies, die ein Etikett mit Text, Linien und Barcodes als einfache Befehle beschreibt, und die meisten Industrie-Etikettendrucker verstehen sie. In diesem Artikel unserer [Druck](/de/hardware/drucker/)-Reihe bauen wir ein Standard-Versandetikett in ZPL und drucken es aus einer Peakboard-Anwendung auf einem Bixolon XD5-40.

Vor ein paar Wochen haben wir eine Einführung gegeben, [wie man mit Peakboard druckt](/de/hardware/drucker/seiko-slp720rt/), und dort erklärt, wie die Printer-Extension mit High-Level-Befehlen funktioniert. In einem weiteren Artikel haben wir gezeigt, wie sich High-Level-Befehle mit Low-Level-[ESC/POS-Befehlen](/de/hardware/drucker/bixolon-srp-q300-esc-pos/) kombinieren lassen.

Im heutigen Artikel geht es um die Zebra Programming Language, kurz ZPL. Das ist eine Druckersteuersprache, die von Zebra Technologies entwickelt wurde - einem Unternehmen, das sich auf Barcodedruck und Etikettierlösungen spezialisiert hat. Mit ZPL bauen und drucken wir ein Standard-Versandetikett.

## Bixolon XD5-40

Für unsere Demo verwenden wir den Drucker [Bixolon XD5-40](https://bixoloneu.com/product/xd5-40-series/). Das ist ein kompakter Etikettendrucker für Thermodirekt- und Thermotransferdruck, ausgelegt für leistungsstarken Barcode- und Etikettendruck im professionellen Umfeld. Typische Einsatzbereiche sind Logistik, Einzelhandel, Gesundheitswesen und Fertigung. Seine Stärke ist es, Versandetiketten, Produktanhänger, Barcode-Aufkleber und andere Klebeetiketten schnell und präzise zu erstellen.

Wir verbinden den Drucker mit demselben Netzwerk, in dem auch unsere Peakboard-Anwendung läuft. Dann notieren wir die IP-Adresse des Druckers im lokalen Netzwerk (die brauchen wir später). Mit der Peakboard-Printer-Extension sind keine zusätzlichen Treiber nötig.

![Bixolon XD5-40 Desktop-Etikettendrucker mit einem Versandetikett vorne im Ausgabeschacht, druckt ZPL-Etiketten aus Peakboard](/assets/2025-05-12/010.png)

## ZPL

ZPL dient dazu, Etiketten, Barcodes und Belege auf Thermodruckern von Zebra zu gestalten und zu drucken. Es ist eine textbasierte Sprache, die mit ASCII-Befehlen festlegt, wie die gedruckte Ausgabe aussehen soll.

Mehr Informationen zu ZPL bietet diese hervorragende, leicht verständliche [Einführung in ZPL](https://labelary.com/zpl.html).

### Beispiel

Hier ein ganz einfaches ZPL-Beispiel:

{% highlight text %}
^XA
^FO50,50^ADN,36,20^FDHello, ZPL!^FS
^XZ
{% endhighlight %}

Und so funktioniert es:

| Teil                  | Erklärung                      |
| --------------------- | ------------------------------ |
| `^XA`                 | Beginn des Etikettenformats.   |
| `^FO50,50`            | Positioniert das Feld.         |
| `^FDHello, World!^FS` | Druckt einen Text.             |
| `^XZ`                 | Ende des Etikettenformats.     |

Das perfekte Werkzeug für die Arbeit mit ZPL ist der [Labelary ZPL Designer](https://labelary.com/viewer.html). Damit erstellen wir das Grundlayout unseres Etiketts. Anschließend ersetzen wir alle variablen Werte durch Peakboard-Platzhalter (wie `#[Size]#`).

Später ersetzen wir in Peakboard die Platzhalter mit Building Blocks durch unsere tatsächlichen Daten.

![Labelary Online Viewer mit ZPL-Code links und gerendertem Versandetikett in 4 x 6 Zoll mit Barcode, Vorlage für Peakboard](/assets/2025-05-12/020.png)

## Die Peakboard-Anwendung

In unserer Peakboard-Anwendung fügen wir eine Datenquelle hinzu, die sich über die POS-Printer-Extension mit dem Drucker verbindet:

![Peakboard-Datenquelle ZPLPrintCustomList MyPrinter mit IP 192.168.2.89 und Port 9100 für den Etikettendrucker Bixolon XD5-40](/assets/2025-05-12/030.png)

Wir bauen eine einfache Oberfläche, in der der Benutzer eine Liefernummer, die Paketgröße und das Paketgewicht eingeben kann:

![Peakboard-Designer-Bildschirm mit Logo von Peakcoffee Logistics, Eingaben Delivery No, Size und Weight und Button Print Label](/assets/2025-05-12/040.png)

Unser Versandetikett enthält einige Elemente, etwa die Absenderadresse, die Empfängeradresse, ein Base64-kodiertes Firmenlogo und drei Peakboard-Platzhalter: `#[DeliveryNumber]#`, `#[Size]#` und `#[Weight]#`.
Hier der ZPL-Code für unser Etikett:

{% highlight text %}
^XA
^FX Top section with logo, name and address.
^CI28
^FO50,50^GFA,4975,4975,25,,:::::::::::::::::::::::::::::::::::gJ0C,gI01E,gI03F,gI07F8,gI0FFC,gH01FFE,gH01EFF,gH03EFF,gH07CFF8,gH0F8FFC,gG01F0FFE,gG03E0IF,gG07C0IF8,gG07C0IFC,gG0F80IFE,g01F00JF,g03E007IF8,X0387C003IF802,X07CF8003IFC0F,X0IFI07IFE1F8,W01IFI0KF7FC,W03FFE060MFE,W07FFC1E1NF,W0F9FC3F3LF3F8,W0FBFC7F7KFE3FC,V01F3PFC1FE,V03E7PFE1FE,V07C7QF1FF,V0F87QF8FF8,U01F0RFEFFC,U03E0RFE7FE,U07C1VF,U0F83VF8,T01F0FFBTFC,T03E3FF9TFE,T07C7FF9TFE,T07DIF9UF,T0FBIF1UF8,S01KF1UFC,S03JFE1JF803NFE,S07JFC3JFN01IF,S0KFC3JFN01IF8,R01KF87JFN01IFC,R03KF8KFN01IFE,R07KF8KFN01IFE,R0LFCKFN01E01F,Q01LFCKFN01C00F,Q03LFEKFN01C007,Q03RF8M01C7C78,Q03SFM01C7E38,T0FN03FCL01C7F1C,T06N03FEL01C7F1E,T06O01FL01C7F8E,T07P0F8K01C7FC7,T0718N078K01C7FC78,T0718L03C38K01C7FE38,T0718L03E38K01C7FE1C,T0718L07E3CK01CI01E,T0718L07E3CK01CJ0E,T071CL07E38K01CJ0E,T070CL07E38K01CJ0E,T038CL07C38K01CJ0E,T038EL0FC7L01CJ0E,T0386L0F07MFCJ0E,T03C6N0NFCJ0E,T01C3M03NFC0FC0E,T01E38L07JFI01C1FF0E,U0E18J03FFCF8FI01C3FF8E,U0FL07FF8E078001C3878E,U078K0IF0E038001C703CE,U03CJ01JFE03LF01FC,U03EJ03JFE03LF01FC,U01F8I0KFE07LF03C,S0TF0MF878,R01gJF,:,::::::Y03CP03E07C,M03FF8N03CP07E1FC,M03FFEN03CP07E1FC,M03IFN03CP0F83E,M03E3FN03CP0F03C,M03E0F8M03CP0F03C,M03E0F83E007E03C3E07C01F03FE7F81F003E,M03E0F87F81FF83C3E1FF0FFC3FEFFC7FC0FF8,M03E0F9FFC1FFC3C7C3FF1FFE3FEFFCFFE1FFC,M03E0F9E3E1C7C3CF87FF1IF3FEFFDF1E1E3E,M03E3F3C1E103C3DF0F813E1F0F03C1E0F3C1E,M03IF3C1E001E3DE0F003C0F8F03C3C0F3C1E,M03FFC3FFE07FE3FC0F007C0F8F03C3IF3FFE,M03FF83FFE1FFE3FC0F007C078F03C3IF3FFE,M03E003FFE3FFE3FE0F007C078F03C3IF3FFE,M03E003C003C1E3DF0F003C0F8F03C3C003C,M03E003C00783E3CF0F803C0F0F03C1E003C,M03E003E047C3E3CF8FC73F3F0F03C1F063E0C,M03E001FFC3FFE3C7C7FF1FFE0F03C1FFE1FFC,M03EI0FFC3FFE3C3E3FF0FFC0F03C0FFE0FFC,M03EI03F81F9E3C3E0FE03F00F03C03FC07F8,,:::::::T0C01F01F8107C3FC607E0F8,T0C03B839C10E62E860E70CC,T0C061C30010C006061C20C,T0C060C700107006061800E,T0C060C63C103C060618007C,T0C060C30C1006060618I0E,T0C071C30C10C606060C30C6,T0FC3F81FC18FE06060FE0FC,T0FC1F00F8103C060603C078,,:::::::::::::::::::::::::::::::::::::::::^FS
^CF0,50
^FO300,50^FDPeakcoffee Logistics Inc.^FS
^CF0,30
^FO300,115^FD1000 Bean Highway^FS
^FO300,155^FDRoastchester, OR 97200^FS
^FO300,195^FDUnited States (USA)^FS
^FO50,250^GB700,3,3^FS

^FX Second section with recipient address and permit information.
^CFA,30
^FO50,300^FDWorkaround GmbH^FS
^FO50,340^FDRupert-Mayerstr. 44^FS
^FO50,380^FDMünchen, BY 81379^FS
^FO50,420^FDGermany^FS
^CFA,15
^FO600,300^GB150,150,3^FS
^FO638,340^FDPermit^FS
^FO638,390^FD40404^FS
^FO50,500^GB700,3,3^FS

^FX Third section with bar code.
^BY5,2
^FO50,550
^BCN,180,Y,N,N
^FD#[DeliveryNumber]#^FS
^FO50,850^GB700,3,3^FS

^FX Third section with package information.
^CFA,30
^FO50,890^FDPackage Size: #[Size]#^FS
^FO50,930^FDWeight: #[Weight]#^FS

^XZ
{% endhighlight %}

Hier der Building-Blocks-Code, der ausgeführt wird, wenn der Benutzer den Button **Print Label** drückt:

![Peakboard-Baustein sendet ZPL-Code an MyPrinter mit Platzhaltern DeliveryNumber, Size und Weight aus den Bildschirmeingaben](/assets/2025-05-12/050.png)

Er nimmt unseren ZPL-Code, ersetzt die drei Platzhalter durch die vom Benutzer eingegebenen Werte und schickt den resultierenden String an den Drucker.

In der Praxis müsste die Absenderadresse vermutlich zuerst aus dem ERP-System geholt werden. Um unser Beispiel einfach zu halten, überspringen wir diesen Schritt und verwenden stattdessen eine feste Absenderadresse.

## Ergebnis

Dieses Video zeigt, wie unsere Anwendung ein Etikett auf einem Bixolon XD5-40 druckt:

{% include youtube.html id="XDnLkoAyqEw" %}

![Gedrucktes Versandetikett von Peakcoffee Logistics mit Absender, Empfänger, Barcode, Größe XL und Gewicht aus Peakboard](/assets/2025-05-12/060.png)