---
title: "RFC_READ_TEXT erklärt am Beispiel von Auftragstexten in Peakboard"
seo_title: "RFC_READ_TEXT erklärt: SAP-Langtexte in Peakboard lesen"
description: "RFC_READ_TEXT liest SAP-Langtexte von außen, hier die Vorgangstexte eines Fertigungsauftrags in Peakboard. Mit Parametern, Lua-Skript und Download."
date: 2024-12-03 12:00:00 +0200
en_url: /How-to-use-RFC_READ_TEXT-to-handle-SAP-production-order-operation-texts-with-Peakboard.html
tags: sap
image: /assets/2024-12-03/title.png
image_header: /assets/2024-12-03/title_landscape.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/SAP-Fertigung-zerlegt-Die-Kapazitaet-eines-Arbeitsplatzes-ermitteln.html
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/Den-perfekten-RFC-Funktionsbaustein-fuer-Peakboard-bauen.html
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/SAP-Fertigung-zerlegt-Die-naechsten-Auftraege-eines-Arbeitsplatzes-mit-der-Transaktion-COOIS-in-Peakboard-abrufen.html
downloads:
  - name: SAPPOOperationText.pbmx
    url: /assets/2024-12-03/SAPPOOperationText.pbmx
---
`RFC_READ_TEXT` ist ein SAP-Funktionsbaustein, der Langtexte von außerhalb von SAP liest: Wir füllen seine Tabelle `TEXT_LINES` mit Textobjekt (`TDOBJECT`), Text-ID (`TDID`) und Textname (`TDNAME`), und SAP liefert die Textzeilen in derselben Tabelle zurück. In diesem Artikel lesen wir damit in Peakboard den Langtext eines Vorgangs im Fertigungsauftrag (Objekt `AUFK`, Text-ID `AVOT`).

Die SAP-Anbindung ist ein [großes Thema](/category/sap) in diesem Blog - vor allem, wenn es um Produktion und Produktionsplanung geht. In diesem Artikel sehen wir uns Langtexte an.

Der Begriff "Langtext" bezeichnet ein Muster, das in vielen SAP-Kontexten und Business-Objekten vorkommt. Mit einem Langtext lassen sich zusätzliche Informationen zu einem Objekt speichern, ohne jede Längenbeschränkung. Alle SAP-Module behandeln Langtexte auf dieselbe Weise.

In unserem Beispiel verarbeiten wir Langtexte eines Vorgangs, der zu einem SAP-Fertigungsauftrag gehört. Der Funktionsbaustein, mit dem wir den Text lesen, funktioniert aber für jeden beliebigen Langtext.

## Langtexte in SAP

Die folgenden Screenshots zeigen, wie ein Langtext in SAP aussieht. Wir starten in der Vorgangszeile. Per Doppelklick auf die Textspalte lässt sich der Langtext anzeigen und bearbeiten. Genau diesen Text soll unsere Peakboard-Anwendung herunterladen.

![Bild](/assets/2024-12-03/010.png)

![Bild](/assets/2024-12-03/020.png)

## Die Peakboard-Anwendung bauen

In einem früheren Artikel haben wir erklärt, wie sich ein [Fertigungsauftrag herunterladen](/de/BAPI-PRODORD-GET-DETAIL-zerlegt-Details-zu-Fertigungsauftraegen-aus-SAP-lesen.html) lässt. Dort haben wir `BAPI_PRODORD_GET_DETAIL` verwendet, um eine Liste der Komponenten zu holen, die im Auftrag verwendet werden.

Hier machen wir dasselbe, laden aber statt der Komponenten die Vorgänge herunter. In der Peakboard-Anwendung platzieren wir zwei Textfelder für die Fertigungsauftragsnummer und die Vorgangsnummer und binden sie an zwei Variablen, die wir später verwenden.

![Bild](/assets/2024-12-03/030.png)

Für die Datenquelle verwenden wir eine XQL-Anweisung, die mit `BAPI_PRODORD_GET_DETAIL` eine Liste der Vorgänge zur angegebenen Fertigungsauftragsnummer herunterlädt. `#[OrderNo]#` ist ein Platzhalter für die Variable `OrderNo`.

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '#[OrderNo]#',
      ORDER_OBJECTS-OPERATIONS = 'X'
   TABLES
      OPERATION
      INTO @RETVAL;
{% endhighlight %}

![Bild](/assets/2024-12-03/040.png)

Uns interessiert nur der Vorgang, den der Benutzer im Textfeld eingegeben hat. Deshalb filtern wir die Vorgangsliste mit einem Dataflow auf genau diesen Vorgang.

![Bild](/assets/2024-12-03/050.png)

Damit haben wir Zugriff auf alle strukturierten Felder des Vorgangs, einschließlich Kurztext und Arbeitsplatz. Aber wie kommen wir an den Langtext des Vorgangs? Die Magie passiert im Refreshed-Skript des Dataflows. Das Refreshed-Skript wird jedes Mal ausgeführt, wenn der Dataflow aktualisiert wird.

## `RFC_READ_TEXT`

Mit dem Funktionsbaustein `RFC_READ_TEXT` lassen sich Langtexte remote herunterladen. Die Verwendung ist allerdings nicht ganz so, wie man es erwarten würde. Wir müssen eine Tabelle namens `TEXT_LINES` mit zwei Attributen sowie einem langen zusammengesetzten Schlüssel füllen, der den Text identifiziert. Werden diese Werte an den Funktionsbaustein geschickt, füllt er die Tabelle mit den Textzeilen des angefragten Textes.
Zu Beginn müssen wir die Tabelle mit diesen Werten füllen:

| Wert | Beschreibung |
| --- | --- |
| `TDOBJECT` | Der Name des abzufragenden Business-Objekts. In unserem Fall ist das `AUFK`, das für den Fertigungsauftrag steht. |
| `TDID` | Der Name des Unterobjekts, das den abzufragenden Text identifiziert. In unserem Fall ist das `AVOT`, der Vorgangstext des Fertigungsauftrags. |
| `TDNAME` | Ein zusammengesetzter Schlüssel. In unserem Fall lautet das Muster `MMMXXXXXXXXXXYYYY`, wobei `MMM` der Mandant ist, `XXXXXXXXXX` die Plannummer des Vorgangs und `YYYY` der Zähler des Vorgangs. |

Der zusammengesetzte Schlüssel wirkt vielleicht seltsam, wenn man mit solchen Schlüsseln nicht vertraut ist, er ist aber tatsächlich leicht zu handhaben. Der Mandant ist fest, und Plannummer und Zähler stehen beide direkt in der Vorgangstabelle zur Verfügung, die der Funktionsbaustein `BAPI_PRODORD_GET_DETAIL` zurückliefert.

![Bild](/assets/2024-12-03/055.png)

Hier ist das Skript, das die Texte holt:

{% highlight lua %}
local con = connections.getfromid('As4kF5peAjw+3MIuEQf3Fc1kEeY=')

local vals = {}

local TextKey = '800' .. data.MyOperation.first.ROUTING_NO .. data.MyOperation.first.COUNTER

vals.MyLines = {
  { TDOBJECT = 'AUFK',
    TDNAME =  TextKey,
    TDID =  'AVOT'
  }
}

con.execute([[
 EXECUTE FUNCTION 'RFC_READ_TEXT'
   TABLES
      TEXT_LINES = @MyLines INTO @Outputlines
  ]], vals)


local LongText = ''
  
for i, line in ipairs(vals.Outputlines) do
  LongText = LongText .. line.TDLINE .. '\r'
end

screens['Screen1'].TxtDescriptionLong.text = LongText
{% endhighlight %}

So funktioniert es:
1. Wir bauen das Tabellenelement auf und füllen es mit den drei Attributen. Den Schlüssel setzen wir aus den Werten der Vorgangstabelle zusammen.
2. Wir führen das XQL aus. Die Zeile `TEXT_LINES = @MyLines INTO @Outputlines` bedeutet, dass die Tabelle vom Aufrufer an SAP geschickt und von SAP auch wieder zurückgegeben wird.
3. Wir iterieren über die Textzeilen der Rückgabetabelle und fügen sie mit Zeilenumbrüchen zu einem einzigen String zusammen.

## Ergebnis

Das Video zeigt das Endergebnis. Der Button löst das Neuladen der Datenquelle aus, und der Dataflow wird automatisch angestoßen. Zum Schluss wird im Refreshed-Skript der Langtext aus SAP abgefragt.

![Bild](/assets/2024-12-03/result.gif)
