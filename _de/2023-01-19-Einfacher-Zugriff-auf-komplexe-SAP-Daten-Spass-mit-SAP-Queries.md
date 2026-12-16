---
title: "SAP Query erklärt und in Peakboard genutzt"
description: "SAP Query erklärt: wie Queries in SQ01 auf Tabellen, Joins oder logischen Datenbanken entstehen und wie Peakboard sie mit einem RFC-Benutzer aufruft."
date: 2023-01-19 12:00:00 +0200
en_url: /sap/sap-query/
tags: sap
image: /assets/2023-01-19/title.png
read_more_links:
  - name: SAP Query-Reporting bei Amazon
    url: https://www.amazon.de/-/en/Stephan-Kaleske/dp/3836218402/ref=sr_1_1?crid=3EUFYNIDSOIH3&keywords=sap+query+reporting&qid=1690095229&sprefix=sap+query+reportin,aps,88&sr=8-1
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
redirect_from:
  - /de/Einfacher-Zugriff-auf-komplexe-SAP-Daten-Spass-mit-SAP-Queries.html
faq:
  - q: Was ist eine SAP Query?
    a: "Eine SAP Query ist ein Bericht, der ohne ABAP-Code definiert wird. Sie basiert auf einem InfoSet, das Daten aus einer Tabelle, einem Tabellen-Join oder einer logischen Datenbank liest, und wird in der Transaktion SQ01 angelegt und ausgeführt. Das Ergebnis erscheint als Liste mit Selektionsbild, genau wie bei einem klassischen SAP-Report."
  - q: Was ist der Unterschied zwischen SQ01 und SQVI?
    a: "SQ01 pflegt SAP Queries, die auf InfoSets aus SQ02 basieren, zu Benutzergruppen aus SQ03 gehören und sich teilen und im globalen Arbeitsbereich transportieren lassen. SQVI ist der QuickViewer für persönliche QuickViews: Er braucht weder InfoSet noch Benutzergruppe, baut direkt auf einer Tabelle, einem Join oder einer logischen Datenbank auf und ist nur für den Benutzer sichtbar, der ihn angelegt hat."
  - q: Wie ruft man eine SAP Query von außen auf?
    a: "SAP Queries lassen sich per RFC ausführen, zum Beispiel mit dem Funktionsbaustein RSAQ_REMOTE_QUERY_CALL. In Peakboard erledigt das die SAP-Datenquelle mit der XQL-Anweisung SELECT * FROM QUERY, die Arbeitsbereich, Benutzergruppe, Query-Namen und optional eine Variante erwartet und nur einen RFC-Benutzer mit passenden Berechtigungen braucht."
permalink: /de/sap/sap-query/
---

Eine SAP Query ist ein Report, den Fachanwender ohne ABAP-Code in der Transaktion `SQ01` definieren, auf Basis einer Tabelle, eines Tabellen-Joins oder einer logischen Datenbank. In diesem Artikel erklären wir den Aufbau einer Query und rufen sie mit der SAP-Datenquelle von Peakboard auf, nur mit einem RFC-Benutzer und ohne Installation in SAP.

SAP Queries lassen sich als sehr frühe Form dessen betrachten, was wir heute Self-Service Business Intelligence nennen. In diesem Artikel sehen wir uns einige Grundlagen zu SAP Queries an und wie sie sich in Peakboard nutzen lassen.

Eine wichtige Sache vorab: In SAP muss nichts installiert werden. Es genügt ein RFC-Benutzer mit ausreichenden Berechtigungen, um auf das System zuzugreifen und eine Query auszuführen. Das war's!

## Der 1-Minuten-Crashkurs

Die Query selbst wird in der Transaktion `SQ01` angelegt und gepflegt. Grundlage einer Query kann eine einfache Tabelle, ein Tabellen-Join oder eine logische Datenbank sein.

Eine logische Datenbank ist eine Art hierarchischer, vordefinierter Tabellen-Join zu einem bestimmten Thema (z. B. Materialbewegungen). Die meisten Queries basieren auf Tabellen-Joins. In der Transaktion `SQ01` lässt sich eine Query auswählen und direkt im SAP GUI ausführen. Bevor wir sie in Peakboard verwenden, ist es wichtig, genau zu verstehen, was die Query tut und wie die Selektion funktioniert.

![SAP-Einstiegsbild SQ01 für Peakboard mit den Queries der Benutzergruppe /SAPQUERY/MB, markiert ist MEVL31 samt InfoSet](/assets/2023-01-19/010.png)

Beim Ausführen einer Query erscheint zunächst ein Selektionsbild, ähnlich wie bei einem klassischen SAP-Report. Wir füllen einige sinnvolle Selektionswerte aus und führen die Query dann aus. Es lohnt sich, die Selektion als Variante zu speichern (das kann uns später auf der Peakboard-Seite das Leben erleichtern).

![Selektionsbild der SAP-Query Purchasing Documents mit Werk 1000, bevor eine Variante für Peakboard gespeichert wird](/assets/2023-01-19/020.png)

Die Ergebnismenge sieht aus wie eine klassische ALV-Grid-Ausgabe mit Spalten und Zeilen.

![ALV-Ausgabe der SAP-Query Purchasing Documents mit Belegart NB, Einkaufsbelegen und Material 100-310 für Peakboard](/assets/2023-01-19/030.png)

## SQ01, SQ02, SQ03 und SQVI

SAP Query verteilt seine Arbeit auf einige Transaktionen:

| Transaktion | Zweck |
|---|---|
| `SQ01` | Queries anlegen, ändern und ausführen |
| `SQ02` | InfoSets pflegen, die Datenquellen der Queries |
| `SQ03` | Benutzergruppen pflegen und Benutzer sowie InfoSets zuordnen |
| `SQVI` | QuickViewer für persönliche QuickViews |

Ein QuickView in `SQVI` funktioniert wie eine Query, kommt aber ohne InfoSets und Benutzergruppen aus: Er baut direkt auf einer Tabelle, einem Join oder einer logischen Datenbank auf und ist nur für den Benutzer sichtbar, der ihn angelegt hat. Damit lässt sich eine Datenauswahl gut ausprobieren. Für alles, was andere Benutzer oder Peakboard ausführen sollen, ist eine echte Query in `SQ01` die bessere Wahl, und ein QuickView lässt sich dort in eine umwandeln.

## Die Begriffe "InfoSet", "Arbeitsbereich" und "Benutzergruppe" verstehen

Bevor wir weitermachen, müssen wir einige Begriffe verstehen. Wie schon im ersten Screenshot zu sehen war, gibt es einige Container, mit denen Queries organisiert und strukturiert werden.

![SQ01 mit markiertem Query-Bereich Global Area, Benutzergruppe /SAPQUERY/MB und InfoSet-Spalte zur Erklärung für Peakboard](/assets/2023-01-19/040.png)

### Benutzergruppen

Benutzergruppen sind eine Art Container, in dem Queries und InfoSets organisiert werden. Der Begriff ist etwas irreführend. Häufig gibt es Benutzergruppen für Themen wie Materialwirtschaft, Logistik, Planung usw., aber das hängt davon ab, wie sich das jeweilige Unternehmen organisiert. Eine allgemeine Regel gibt es nicht. In unserem Beispiel heißt die Benutzergruppe `/SAPQUERY/MB`. `SAPQUERY` ist nur ein Namensraum, und `MB` steht für Materialwirtschaft.

### InfoSet

Ein InfoSet soll die Datenbeschaffung von der Datendarstellung trennen. In unserem Beispiel heißt das InfoSet `/SAPQUERY/MEVL31` und ist einfach ein Tabellen-Join über bestimmte Einkaufsbelegtabellen. Unsere Beispiel-Query `MEVL31` verwendet dieses InfoSet, um die Daten zu beschaffen. Was wir im Selektionsbild oder in der Ausgabe sehen, ist also eigentlich die Query. Was im Hintergrund passiert, erledigt aber das InfoSet. Natürlich ist es sinnvoll, dass sich mehrere Queries ein InfoSet teilen, denn sie stellen nur unterschiedliche Sichten auf dasselbe InfoSet dar.

### Arbeitsbereich

Es gibt zwei Arbeitsbereiche, in denen InfoSets, Queries und Benutzergruppen abgelegt werden. Der globale Arbeitsbereich steht allen Benutzern zur Verfügung und kann nur im SAP-Entwicklungssystem gepflegt werden. Der lokale Arbeitsbereich ist eher benutzerspezifisch und kann direkt im Produktivsystem angelegt werden.
Manchmal werden statt "global" und "lokal" auch die Begriffe "mandantenübergreifend" und "mandantenabhängig" verwendet. Sie bedeuten dasselbe (warum die Namensgebung bei SAP so uneinheitlich ist, versteht niemand).

## SAP Queries in Peakboard verwenden

In Peakboard lassen sich SAP Queries als Teil der XQL-Syntax in einer SAP-Datenquelle verwenden. Sie folgen dieser Struktur:

{% highlight SQL %}
SELECT * FROM QUERY 'A|B|C' USING 'V'
{% endhighlight %}

`A` ist der Arbeitsbereich (`L` für lokal, `G` für global), `B` die Benutzergruppe, `C` der eigentliche Name der Query und `V` der Name der Variante, die zuvor im SAP GUI gespeichert wurde.

Wenden wir dieses Muster auf unsere Beispiel-Query an:

{% highlight SQL %}
SELECT * FROM QUERY 'G|/SAPQUERY/MB/|MEVL31' 
USING 'PLANT1000'
{% endhighlight %}

Hier der Screenshot mit unseren Beispieldaten:

![Peakboard-SAP-Datenquelle liest Query MEVL31 der Gruppe /SAPQUERY/MB mit Variante PLANT1000, Vorschau mit EKKO-Spalten](/assets/2023-01-19/050.png)

Für komplexe Selektionen ist es eine sehr gute Idee, Varianten zu verwenden, weil sich die XQL-Anweisung dadurch super einfach aufbauen und verstehen lässt. In manchen Situationen kann es aber sinnvoll sein, KEINE Variante zu verwenden und die Selektionsoption stattdessen so direkt in der Anweisung zu füllen:

{% highlight SQL %}
SELECT * FROM QUERY 'A|B|C' WHERE CRIT1, CRIT2
{% endhighlight %}

Das Kriterium `CRIT` bezieht sich auf den Namen der Selektionsoption. Um diesen Namen herauszufinden, gehen wir ins Selektionsbild, setzen den Cursor in das Feld, drücken `F1` und klicken dann auf `Technical Information`. Im Dialog wird dann der Name der Selektionsoption angezeigt. Das Suffix `-LOW` gehört dabei nicht zum Namen. In diesem Beispiel lautet der Name also einfach `SP$00023`.

![SAP-Dialog Technische Info zum Feld Werk der Query mit dem Dynprofeld SP$00023-LOW für die XQL-Abfrage in Peakboard](/assets/2023-01-19/060.png)

Mit dieser Information können wir jetzt das Kriterium aufbauen. Zum Vergleichen können wir `=` oder einfach die üblichen SAP-Operatoren verwenden. In unserem Fall ist das `EQ` für "gleich". Um das Werk auf 1000 einzuschränken, sieht das XQL also so aus:

{% highlight SQL %}
SELECT * FROM QUERY 'G|/SAPQUERY/MB/|MEVL31'
   WHERE
SP$00023 EQ '1000'
{% endhighlight %}

Noch ein Beispiel: Zusätzlich schränken wir die Materialnummer (Selektionsoption `SP$00018`) auf Materialnummern ein, die mit 100 beginnen. Dafür verwenden wir `MP` für "entspricht Muster" und ein Sternchen. Los geht's:

{% highlight SQL %}
SELECT * FROM QUERY 'G|/SAPQUERY/MB/|MEVL31'
   WHERE
SP$00023 EQ '1000',
SP$00018 MP '100*'
{% endhighlight %}

![Peakboard-SAP-Datenquelle fragt MEVL31 mit WHERE SP$00023 EQ 1000 und SP$00018 MP 100* ab, Vorschau mit Bestellungen](/assets/2023-01-19/070.png)

## Fazit

SAP Queries in Peakboard zu verwenden, ist einfach und bequem. Wo immer Queries möglich sind, sollten wir sie nutzen, statt auf Tabellen oder Reports auszuweichen. Allerdings kann der SAP-Query-Prozessor nicht mehr als etwa 10000 Zeilen extrahieren. Deshalb eignet er sich nicht für jeden Anwendungsfall.

## Weitere Artikel zu SAP

Wenn eine Query nicht reicht, kann Peakboard auch klassische SAP-Reports ausführen, wie unser Artikel zum [Ausführen von SAP-Reports](/de/sap/reports-ausfuehren/) zeigt. Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
