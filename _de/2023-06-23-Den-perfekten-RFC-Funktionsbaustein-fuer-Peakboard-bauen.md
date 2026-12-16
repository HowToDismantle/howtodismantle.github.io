---
title: "RFC-Funktionsbaustein für Peakboard anlegen"
description: "Ein RFC-Funktionsbaustein ist die ideale SAP-Schnittstelle für Peakboard: skalare Importe, eine Ergebnistabelle. Wir bauen einen für einen Auslieferungsmonitor."
date: 2023-06-23 12:00:00 +0200
en_url: /sap/rfc-function-module/
tags: sap
image: /assets/2023-06-23/title.jpg
redirect_from:
  - /de/Den-perfekten-RFC-Funktionsbaustein-fuer-Peakboard-bauen.html
permalink: /de/sap/rfc-funktionsbaustein/
---

Ein RFC-Funktionsbaustein ist ein remotefähiger ABAP-Funktionsbaustein, den andere Systeme aufrufen können, und für Peakboard hat der ideale Baustein skalare Importparameter und liefert genau eine Tabelle. In diesem Artikel bauen wir einen solchen RFC-Funktionsbaustein, `Z_PB_DELIVERY_MONITOR`, für einen Auslieferungsmonitor und rufen ihn aus Peakboard auf.

Mit den verfügbaren Peakboard-Konnektoren gibt es mehrere Möglichkeiten, auf verschiedene SAP-Objekte zuzugreifen: Reports, MDX, BAPIs/Funktionsbausteine, Tabellen, Queries usw. Welche die richtige ist, hängt oft davon ab, was bereits vorhanden ist und was der Kunde selbst bauen kann. Ein Beispiel: Gibt es bereits einen Report, der die gesuchten Daten liefert, nehmen wir den Report. Lassen sich die Daten einfach aus ein oder zwei Tabellen holen, die nicht zu groß und zu lang sind, nehmen wir die Tabellen.

Die Frage ist aber: Wenn wir völlig frei in der Wahl der Waffen sind, wie würden wir dann die perfekte SAP-Schnittstelle bauen? Die Antwort: Die ideale Schnittstelle ist ein remote-fähiger Funktionsbaustein (RFC). Und dieser RFC sollte bestimmten Regeln folgen, damit das Leben so einfach wie möglich wird. Diese Regeln beschreibt dieser Artikel.

## Der SAP-Entwicklungsteil

In unserem Beispiel bauen wir einen Lieferungsmonitor. Für eine bestimmte Versandstelle (englisch: *shipping point*) wollen wir einige Details zu den Lieferungen auflisten, die an dieser Versandstelle auf ihre Bearbeitung warten. Der RFC, den wir bauen, heißt `Z_PB_DELIVERY_MONITOR`. Wichtig ist, dass er remote-fähig ist.

![SAP Function Builder mit den Eigenschaften von Z_PB_DELIVERY_MONITOR, Option Remote-Enabled Module für Peakboard gewählt](/assets/2023-06-23/010.png)

Im Bereich `Import` führen wir alle Parameter auf, die sich ändern können. Nehmen wir an, wir wollen den Funktionsbaustein für verschiedene Versandstellen wiederverwenden. Also fügen wir einen Parameter für die Versandstelle hinzu. (Echte, professionelle SAP-Entwickler halten sich an Namenskonventionen wie das Präfix `I_`, um einen Import-Parameter zu kennzeichnen.)

![Import-Reiter des Peakboard-RFC-Bausteins Z_PB_DELIVERY_MONITOR mit Parameter I_VSTEL LIKE LIKP-VSTEL, Vorschlagswert 1000](/assets/2023-06-23/020.png)

Weiter geht es mit dem Bereich für die Tabellen. Hier gibt es genau eine Tabelle, die der RFC zurückgibt.

![Tabellen-Reiter des Peakboard-RFC-Bausteins Z_PB_DELIVERY_MONITOR mit Rückgabetabelle T_DELIVERIES vom Typ ZPBDELIVERYMONITOR](/assets/2023-06-23/030.png)

Die Tabellenstruktur sollte exakt der Ergebnismenge der zurückzugebenden Daten entsprechen. Deshalb legen wir zuerst in der Transaktion `SE11` eine Struktur an, die genau die Signatur der Daten abbildet, die später zurückgegeben werden.

![SE11-Struktur ZPBDELIVERYMONITOR für Peakboard mit 12 Komponenten wie VBELN, ERDAT, VSTEL, KUNNR, BTGEW und ITEMS](/assets/2023-06-23/040.png)

## Der Quellcode

Sehen wir uns den Quellcode an.

![Quelltext von Z_PB_DELIVERY_MONITOR für Peakboard mit einem SELECT auf LIKP, TVSTT und KNA1 in die Tabelle T_DELIVERIES](/assets/2023-06-23/050.png)

Hier ist der vollständige Quellcode. Wie zu sehen ist, besteht der Code eigentlich nur aus einem einzigen Aufruf: einer Datenbankabfrage, die die Daten direkt in die Rückgabetabelle schreibt. In der Praxis ist der Code vielleicht etwas komplizierter, aber dieses Beispiel zeigt einige nützliche Konzepte, denn die Daten werden bereits aus verschiedenen Tabellen zusammengeführt (Join), gefiltert und aggregiert. Alles in einem einzigen Aufruf.

{% highlight abap %}
FUNCTION z_pb_delivery_monitor.
*"----------------------------------------------------------------------
*"*"Local Interface:
*"  IMPORTING
*"     VALUE(I_VSTEL) LIKE  LIKP-VSTEL DEFAULT 1000
*"  TABLES
*"      T_DELIVERIES STRUCTURE  ZPBDELIVERYMONITOR
*"----------------------------------------------------------------------

  SELECT
      likp~vbeln
      likp~erdat
      likp~vstel
      tvstt~vtext AS vtext
      likp~anzpk
      likp~kunnr
      likp~btgew
      likp~gewei
      kna1~name1
      kna1~pstlz
      kna1~ort01
      COUNT(*) AS items
    INTO CORRESPONDING FIELDS OF TABLE
      t_deliveries
    FROM likp INNER JOIN lips
      ON likp~vbeln = lips~vbeln
      INNER JOIN kna1
      ON likp~kunnr = kna1~kunnr
      INNER JOIN tvstt
      ON likp~vstel = tvstt~vstel
    WHERE likp~vstel = i_vstel
     AND tvstt~spras = sy-langu
    GROUP BY
      likp~vbeln
      likp~erdat
      likp~vstel
      likp~anzpk
      likp~kunnr
      likp~btgew
      likp~gewei
      tvstt~vtext
      kna1~name1
      kna1~pstlz
      kna1~ort01
  .
ENDFUNCTION.
{% endhighlight %}

## Der Peakboard-Teil

Wenn der RFC so perfekt vorbereitet ist, ist die Integration in Peakboard ein Kinderspiel. Der XQL-Code ruft einfach den RFC mit der Versandstelle auf und verarbeitet die Rückgabetabelle. Das war's! Diese perfekte Tabelle lässt sich jetzt direkt in der Anwendungslogik verwenden.

![Peakboard-SAP-Datenquelle ruft Z_PB_DELIVERY_MONITOR mit I_VSTEL 1000 auf, die Vorschau zeigt Lieferungen mit Kundennamen](/assets/2023-06-23/060.png)

## Fazit

Wenn die Entscheidung ansteht, welche SAP-Schnittstelle zum Einsatz kommen soll, lohnt es sich, an dieses Beispiel zu denken. Es gilt als perfekt, weil alle Berechnungen in SAP stattfinden, mit einem einzigen Aufruf. Es werden keinerlei überflüssige Daten nach Peakboard heruntergeladen, und die Datenverarbeitung in Peakboard ist auch nicht unnötig kompliziert.
