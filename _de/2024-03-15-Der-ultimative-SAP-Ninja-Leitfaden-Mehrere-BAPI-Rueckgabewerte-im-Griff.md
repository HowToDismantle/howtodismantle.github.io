---
title: "BAPI-Return-Tabellen in Peakboard auswerten"
description: "BAPI-Rückgaben kommen oft in mehreren Tabellen und Strukturen, eine Peakboard-Datenquelle liefert genau eine Tabelle. Wir zeigen drei Lösungswege in Peakboard."
date: 2024-03-15 12:00:00 +0200
en_url: /sap/bapi-return/
tags: sap
image: /assets/2024-03-15/title.png
read_more_links:
  - name: Fragen und Diskussion auf Reddit (Englisch)
    url: https://www.reddit.com/r/Peakboard/comments/1bksdhn/how_to_handle_multiple_returns_values_in_sap/
  - name: Artikel rund um SAP
    url: https://how-to-dismantle-a-peakboard-box.com/de/sap/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: BAPI_PRODORD_GET_DETAIL zerlegt - Details zu Fertigungsaufträgen aus SAP lesen
    url: /de/sap/bapi-prodord-get-detail/
downloads:
  - name: SAPSuperSophisticatedBAPICalls.pbmx
    url: /assets/2024-03-15/SAPSuperSophisticatedBAPICalls.pbmx
redirect_from:
  - /de/Der-ultimative-SAP-Ninja-Leitfaden-Mehrere-BAPI-Rueckgabewerte-im-Griff.html
permalink: /de/sap/bapi-return/
---

Viele SAP-BAPIs liefern ihr Ergebnis in mehreren Tabellen und Strukturen, eine Peakboard-Datenquelle liefert dagegen genau eine Tabelle. In diesem Artikel zeigen wir drei Wege, BAPI-Return-Tabellen und -Strukturen in Peakboard auszuwerten, am Beispiel von `BAPI_PRODORD_GET_DETAIL`.

In einem früheren Artikel haben wir besprochen, [wie ein idealer SAP-RFC-Funktionsbaustein für die Anbindung an Peakboard aussieht](/de/sap/rfc-funktionsbaustein/). Die Grundidee: Der RFC hat mehrere skalare Eingabeparameter und gibt eine einzige Tabelle mit den Nutzdaten zurück. Diese Architektur passt perfekt zur Peakboard-Seite, denn jede Datenquelle liefert genau eine Tabelle. In der Praxis sieht es allerdings oft anders aus.

In der Praxis haben wir es häufig mit Funktionsbausteinen zu tun, die nicht in diese Struktur passen. Das gilt besonders für die Standard-BAPIs von SAP. Die eigentlichen Nutzdaten kommen dort oft in mehreren Tabellen oder in mehreren skalaren, nicht tabellenartigen Datenstrukturen zurück. Dieser Artikel zeigt, wie wir in Peakboard mit dieser Situation umgehen.

Für die folgenden drei Beispiele verwenden wir den Standard-BAPI `BAPI_PRODORD_GET_DETAIL`. Zu diesem BAPI gibt es auch einen eigenen Artikel: [So verwenden wir `BAPI_PRODORD_GET_DETAIL`](/de/sap/bapi-prodord-get-detail/).

## Mehrere Tabellen verarbeiten

Mit unserem Beispiel-BAPI `BAPI_PRODORD_GET_DETAIL` können wir mehrere Tabellen abrufen, die zu einem bestimmten Fertigungsauftrag gehören. Angenommen, wir wollen die beiden Tabellen `COMPONENT` (für die im Fertigungsauftrag verwendeten Materialien) und `HEADER` (für zusätzliche Informationen zum Fertigungsauftrag) abrufen.

Für die Tabelle `COMPONENT` nutzen wir die normale Ausgabe der Datenquelle. Für die Tabelle `HEADER` brauchen wir eine Variablenliste. Der folgende Screenshot zeigt, wie die Variablenliste angelegt wird. Der Trick: Die Spaltennamen müssen exakt den Namen der SAP-Tabellenspalten entsprechen, die wir übernehmen wollen. In diesem Beispiel verwenden wir nur 4 Spalten. Auch der Datentyp muss passen.

![Peakboard-Variablenliste Header mit den Spalten PRODUCTION_PLANT, MATERIAL, RESERVATION_NUMBER und TARGET_QUANTITY wie in SAP](/assets/2024-03-15/010.png)

Weiter geht es mit der SAP-Datenquelle. Normalerweise verwenden wir das reservierte Wort `@RETVAL`, damit die Ausgabe der Datenquelle der Ausgabe der Tabelle entspricht. Genauso machen wir es mit der Tabelle `COMPONENT`.

Für die Tabelle `HEADER` verwenden wir das Zeichen `@`, gefolgt vom Namen der Variablenliste. So legt die Datenquelle die Tabelle in dieser Variablenliste ab. Da wir dieselben Spaltennamen verwendet haben, weiß die Datenquelle, in welche Spalte welche Daten gehören.

Hier das XQL und ein Screenshot der Datenquelle:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X',
      ORDER_OBJECTS-HEADER = 'X'
   TABLES
      COMPONENT INTO @RETVAL,
      HEADER INTO @Header
{% endhighlight %}

![Peakboard-SAP-Datenquelle ruft BAPI_PRODORD_GET_DETAIL auf, COMPONENT INTO @RETVAL und HEADER INTO @Header in der XQL](/assets/2024-03-15/020.png)

Und hier das Endergebnis mit den beiden Tabellen-Controls. Eines ist an die Ausgabe der Datenquelle gebunden, das andere an die Variablenliste.

![Peakboard-Bildschirm Get Production Order Components And Header mit Komponententabelle und Kopftabelle für Werk 1000](/assets/2024-03-15/030.png)

## Mehrere skalare, nicht tabellenartige Parameter verarbeiten

Unser Beispiel-BAPI hat eine Rückgabestruktur namens `RETURN`. Diese Struktur enthält Informationen über mögliche Fehler (zum Beispiel eine ungültige Fertigungsauftragsnummer). Ein Attribut der Struktur ist `TYPE` (`E` für Error), ein anderes `MESSAGE` (für die eigentliche Fehlermeldung). Angenommen, wir wollen diese Informationen verarbeiten.

Zuerst brauchen wir zwei Variablen mit dem passenden Datentyp. Wir nennen sie `ReturnType` und `ReturnMessage`.

![Peakboard-Designer mit den String-Variablen ReturnMessage und ReturnType, Startwert N/A, für die BAPI-Struktur RETURN](/assets/2024-03-15/040.png)

Jetzt können wir diese Variablen genauso ansprechen wie die Tabellen im vorherigen Beispiel, nämlich mit `@MyVariable`. Hier das XQL:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = 'XXX',
      ORDER_OBJECTS-COMPONENTS = 'X'
   IMPORTS
      RETURN-TYPE INTO @ReturnType,
      RETURN-MESSAGE INTO @ReturnMessage
   TABLES
      COMPONENT INTO @RETVAL
{% endhighlight %}

Und hier das Ergebnis. Die beiden Variablen sind an zwei Textfelder gebunden, und durch die Abfrage eines nicht vorhandenen Fertigungsauftrags wird ein Fehler ausgelöst.

![Peakboard-Bildschirm mit Schaltfläche Process Single Return Values, Textfelder zeigen Typ E und Order XXX does not exist](/assets/2024-03-15/050.png)

## Funktionen ohne Rückgabetabelle verarbeiten

In den beiden letzten Beispielen hatten wir immer mindestens eine Rückgabetabelle, um die nutzbare Ausgabe der SAP-Datenquelle zu befüllen. Nehmen wir nun an, ein RFC-Funktionsbaustein gibt überhaupt keine Tabellen zurück, sondern hat nur skalare Rückgabeparameter. Dafür nehmen wir unseren Beispiel-BAPI und ignorieren einfach die Tabelle. Wie verarbeiten wir also die Rückgabewerte und machen daraus eine Tabelle als Ausgabe der Datenquelle?

Auch hier nutzen wir wieder den Parameter `@RETVAL`, um die Ausgabetabelle anzusprechen. Wenden wir ihn auf skalare Werte an, macht die SAP-Datenquelle daraus eine Tabelle mit genau einer Zeile und legt die Daten dort ab. Den Spaltennamen geben wir an, indem wir ihn durch `$` getrennt anhängen. `@RETVAL$MyColumn` speichert den Wert also in der Spalte `MyColumn`.

Hier das XQL:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = 'XXX',
      ORDER_OBJECTS-COMPONENTS = 'X'
   IMPORTS
      RETURN-TYPE INTO @RETVAL$TYPE,
      RETURN-MESSAGE INTO @RETVAL$MESSAGE
{% endhighlight %}

So sieht die Datenquelle aus:

![Peakboard-SAP-Datenquelle importiert RETURN-TYPE und RETURN-MESSAGE in @RETVAL-Spalten, Vorschau mit einer Zeile Order XXX](/assets/2024-03-15/060.png)

Und hier die Vorschau. Die Ausgabetabelle der Datenquelle ist an ein Tabellen-Control gebunden.

![Peakboard-Tabellensteuerelement mit der einzeiligen Ausgabe der Datenquelle, TYPE E und MESSAGE Order XXX does not exist](/assets/2024-03-15/070.png)

## Fazit

Dieser Artikel zeigt, dass es gar nicht so schwer ist, aus der klassischen Ein-Tabellen-Ausgabe auszubrechen, die für jede Peakboard-Datenquelle gilt. Gerade in der Welt der SAP-Funktionsbausteine müssen wir flexibler sein, denn SAP ist es nicht :-)
