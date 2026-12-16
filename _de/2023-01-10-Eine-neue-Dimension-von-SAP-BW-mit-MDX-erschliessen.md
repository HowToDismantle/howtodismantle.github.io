---
title: "SAP-MDX-Abfragen auf SAP BW mit Peakboard"
description: "SAP MDX ist die Abfragesprache für Cubes und Queries in SAP BW. Wir erklären die Grundsyntax, testen sie in MDXTEST und führen MDX-Abfragen aus Peakboard aus."
date: 2023-01-10 12:00:00 +0200
en_url: /sap/sap-mdx/
tags: sap
image: /assets/2023-01-10/title.png
read_more_links:
  - name: MDX bei Wikipedia (Englisch)
    url: https://en.wikipedia.org/wiki/MultiDimensional_eXpressions
  - name: MDX bei SAP
    url: https://help.sap.com/doc/saphelp_nw75/7.5.5/de-DE/14/a3639e028a144d8c8b7dd403b22a1a/frameset.htm
downloads:
  - name: SAPMDX.pbmx
    url: /assets/2023-01-10/SAPMDX.pbmx
redirect_from:
  - /de/Eine-neue-Dimension-von-SAP-BW-mit-MDX-erschliessen.html
permalink: /de/sap/sap-mdx/
---

SAP MDX (Multidimensional Expressions) ist die Abfragesprache für Cubes und Queries in SAP BW, mit Mengen von Elementen in Zeilen und Spalten, ähnlich wie ein SQL-Statement; ausprobieren lassen sich Statements in der Transaktion `MDXTEST`. In diesem Artikel erklären wir die Grundsyntax und führen MDX-Abfragen auf SAP BW mit der SAP-Datenquelle von Peakboard aus.

SAP Business Warehouse (BW) lässt sich als Modul im SAP-Produktportfolio betrachten, das für Analysen eingesetzt wird. Üblicherweise senden die Module der operativen Umgebung (z. B. FI für Finanzwesen oder MM für Materialwirtschaft) ihre Daten an das BW. Dort werden die Daten zu speziellen Reporting-Objekten wie InfoObjects, Cubes, DSOs usw. verarbeitet. Am Ende dieser Kette stehen Visualisierungswerkzeuge wie BusinessObjects (BO) oder auch einfach Excel, die auf diese BW-Objekte zugreifen.

SAP ist nicht der einzige Softwarehersteller, der Lösungen für die Datenanalyse anbietet; es gibt noch viele weitere. Deshalb hat die Branche einen standardisierten Weg entwickelt, um auf Objekte im Analysesystem zuzugreifen. Dieser Standard heißt MDX (Multidimensional Expressions). Es handelt sich um eine Art Sprache, mit der sich genau festlegen lässt, welche Daten wie abgefragt werden. Wenn wir auf die Daten in einem SAP BW zugreifen wollen, verwenden wir dafür MDX.

Es dauert eine Weile, MDX vollständig zu verstehen, daher lohnt sich eine Suche nach weiterem Material im Netz. Es gibt unzählige Artikel und Videos zum Selbstlernen. Dieser Artikel ist nur ein Crashkurs zu den Grundlagen. Das reicht nicht aus, um das Wissen abzudecken, das für den Bau von Abfragen in der Praxis nötig ist.

## Der 1-Minuten-Crashkurs

Wer Zugriff auf ein SAP-BW-Testsystem hat, lernt MDX am besten mit der Transaktion `MDXTEST`. Dort lassen sich MDX-Anweisungen eingeben und direkt ausführen, und es gibt Hilfe zu den Metadaten (Dimensionen) des abzufragenden Cubes. Der Screenshot zeigt `MDXTEST` mit dem Cube `0D_DECU` (Metadaten im linken Bereich). Das ist ein Vertriebs-Demo-Cube von SAP, der sich ideal zum Ausprobieren eignet.

![SAP-Transaktion MDXTEST für Peakboard mit dem Metadatenbaum des Cubes 0D_DECU und einer MDX-Abfrage auf drei Kennzahlen](/assets/2023-01-10/010.png)

Der grundlegende Aufbau einer MDX-Anweisung ähnelt dem einer SQL-Anweisung. Hier das allgemeine Format:

{% highlight mdx %}
SELECT 
    { [Measure].[MeasureName] } ON COLUMNS,
    { ([Dimension].[Hierarchy].[Member] ) } ON ROWS
FROM [Cube]
WHERE ( [Dimension].[Hierarchy].[Member] )
{% endhighlight %}

Sehen wir uns das im Einzelnen an:

`SELECT`: Wie in SQL legt diese Anweisung fest, was im Abfrageergebnis erscheinen soll. Darauf folgt die Anweisung `ON COLUMNS`, die dieses Ergebnis auf der Spaltenachse der Ergebnismenge platziert.

`ON COLUMNS`: Diese Anweisung legt fest, welche Daten in die Spalten der Ergebnismenge kommen. Typischerweise ist das die Kennzahl, die uns interessiert.

`ON ROWS`: Diese Anweisung legt fest, welche Daten in die Zeilen der Ergebnismenge kommen. Oft ist das eine Hierarchie von Membern innerhalb einer Dimension.

`FROM [Cube]`: Diese Anweisung legt den Cube fest, aus dem die Daten abgefragt werden.

`WHERE`: Mit dieser Anweisung wird der Cube nach einer oder mehreren Dimensionen geschnitten. Die Klausel ist optional und kann zum Filtern der Daten verwendet werden.

Mit den geschweiften Klammern `{ }` werden in MDX Mengen (Sets) definiert. Sie können ein oder mehrere Member enthalten. Ein Member ist ein Element einer Dimension. In der Zeitdimension sind zum Beispiel `2020` und `January` Member.

Hier ein Beispiel für den Cube `0D_DECU`. Wir wählen die drei Kennzahlen `0D_COST`, `0D_NETVLINV` und `0D_INV_QTY` als Spalten und legen den Buchungskreis (`0D_CO_CODE`) in die Zeilen.

{% highlight mdx %}
SELECT
NON EMPTY
  { [Measures].[0D_COST],
    [Measures].[0D_NETVLINV],
    [Measures].[0D_INV_QTY] }
ON COLUMNS,
  { [0D_CO_CODE] }
ON ROWS
FROM
  [$0D_DECU]
{% endhighlight %}

So sieht das im Ergebnisfenster von `MDXTEST` aus. In den Zeilen stehen nicht nur die einzelnen Buchungskreise, sondern auch die Summe über alle Buchungskreise (erste Zeile). Außerdem gibt es eine Zeile mit den Verkaufsvorgängen ohne Buchungskreis (gekennzeichnet durch `#`; die Summe ist in diesem Fall 0).

![MDXTEST-Ergebnis für Peakboard mit Kosten, Nettowert und fakturierter Menge für alle Buchungskreise, IDES, Century Inc. usw.](/assets/2023-01-10/020.png)

Probieren wir eine kleine Variante aus. Wie im Abschnitt `ON ROWS` zu sehen ist, wählen wir nur ein Datentupel aus - nämlich die beiden Buchungskreise 1000 und 2000.

{% highlight mdx %}
SELECT
NON EMPTY
  { [Measures].[0D_COST],
    [Measures].[0D_NETVLINV],
    [Measures].[0D_INV_QTY] }
ON COLUMNS,
  { [0D_CO_CODE].[1000],
    [0D_CO_CODE].[2000] }
ON ROWS
FROM
  [$0D_DECU]
{% endhighlight %}

Damit beschränkt sich die Ergebnismenge auf diese beiden Zeilen:

![MDXTEST-Ergebnis für Peakboard, beschränkt auf die Buchungskreise 1000 und 2000, mit Kosten, Nettowert und Menge](/assets/2023-01-10/030.png)

## MDX in Peakboard verwenden

MDX aus einer SAP-Datenquelle in Peakboard heraus auszuführen, ist ganz einfach. Mit dem Befehl `EXECUTE MDX` übergeben wir das ursprüngliche MDX für das BW-System. Es wird ohne jede Interpretation direkt an SAP weitergereicht:

{% highlight SQL %}
EXECUTE MDX | <MyMDXStatement> |;
{% endhighlight %}

Wir setzen einfach das MDX ein:

{% highlight SQL %}
EXECUTE MDX |
SELECT NON EMPTY
  { [Measures].[0D_COST], [Measures].[0D_NETVLINV],
    [Measures].[0D_INV_QTY] }
ON COLUMNS,
  { [0D_CO_CODE].[1000], [0D_CO_CODE].[2000] }
ON ROWS
FROM
  [$0D_DECU] |;
{% endhighlight %}

![Peakboard-SAP-Datenquelle mit EXECUTE-MDX-Anweisung für die Buchungskreise 1000 und 2000 und Vorschau der beiden Zeilen](/assets/2023-01-10/040.png)

Für dynamische MDX-Anweisungen lassen sich problemlos Variablen verwenden. Dieses Beispiel zeigt, wie ein Buchungskreis dynamisch eingesetzt wird.

![Peakboard-SAP-Datenquelle MDX02 setzt die String-Variable MyCompanyCode in die MDX-Zeilenachse ein, Vorschau zeigt nur IDES](/assets/2023-01-10/050.png)

Zum Schluss das Ergebnis der beiden Beispielanweisungen (eine für alle Buchungskreise und eine, die über eine Variable auf einen Buchungskreis eingeschränkt ist). Spaltenüberschriften und Formatierung sorgen dafür, dass die Tabellen schöner aussehen.

![Peakboard Runtime mit zwei formatierten Tabellen zu Kosten, Nettowert und Menge je Buchungskreis, einmal alle, einmal IDES](/assets/2023-01-10/060.png)
