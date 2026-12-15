---
title: "RFC_READ_TEXT erklärt am Beispiel von Auftragstexten in Peakboard"
seo_title: "RFC_READ_TEXT erklärt: SAP-Langtexte in Peakboard lesen"
description: "RFC_READ_TEXT liest SAP-Langtexte von außen, hier die Vorgangstexte eines Fertigungsauftrags in Peakboard. Mit Parametern, Lua-Skript und Download."
date: 2024-12-03 12:00:00 +0200
en_url: /sap/rfc-read-text/
tags: sap
image: /assets/2024-12-03/title.png
image_header: /assets/2024-12-03/title_landscape.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/sap/arbeitsplatzkapazitaet/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/sap/coois/
downloads:
  - name: SAPPOOperationText.pbmx
    url: /assets/2024-12-03/SAPPOOperationText.pbmx
redirect_from:
  - /de/Mit-RFC-READ-TEXT-Vorgangstexte-von-SAP-Fertigungsauftraegen-in-Peakboard-verarbeiten.html
faq:
  - q: Was macht RFC_READ_TEXT?
    a: "RFC_READ_TEXT ist ein RFC-fähiger SAP-Funktionsbaustein, der Langtexte von außerhalb von SAP liest. Er funktioniert für jedes Objekt mit Langtexten, etwa Fertigungsaufträge, Materialien oder Bestellungen, und liefert den Text zeilenweise zurück."
  - q: Welche Parameter braucht RFC_READ_TEXT?
    a: "Für den Schlüssel hat er keine Importparameter. Stattdessen wird die Tabelle TEXT_LINES mit dem Textobjekt TDOBJECT, der Text-ID TDID und dem Textnamen TDNAME gefüllt, zum Beispiel AUFK, AVOT und Mandant plus Plannummer und Vorgangszähler. SAP füllt dieselbe Tabelle mit den Textzeilen und gibt sie im Feld TDLINE zurück."
  - q: Wie liest man SAP-Langtexte von außen aus?
    a: "Von außen werden Langtexte per RFC mit dem Funktionsbaustein RFC_READ_TEXT gelesen. Zuerst werden Textobjekt, Text-ID und Textname im Texteditor von SAP über Springen > Kopf ermittelt, dann werden diese Schlüssel in der Tabelle TEXT_LINES übergeben und die zurückgegebenen Zeilen zu einem Text verbunden."
permalink: /de/sap/rfc-read-text/
---
`RFC_READ_TEXT` ist ein SAP-Funktionsbaustein, der Langtexte von außerhalb von SAP liest: Wir füllen seine Tabelle `TEXT_LINES` mit Textobjekt (`TDOBJECT`), Text-ID (`TDID`) und Textname (`TDNAME`), und SAP liefert die Textzeilen in derselben Tabelle zurück. In diesem Artikel lesen wir damit in Peakboard den Langtext eines Vorgangs im Fertigungsauftrag (Objekt `AUFK`, Text-ID `AVOT`).

**Kurz gefasst**

- `RFC_READ_TEXT` ist ein RFC-fähiger SAP-Funktionsbaustein, der Langtexte beliebiger Geschäftsobjekte von außerhalb von SAP liest.
- Ein Langtext wird über drei Werte identifiziert: das Textobjekt `TDOBJECT`, die Text-ID `TDID` und den Textnamen `TDNAME`.
- Die Schlüssel kommen in die Tabelle `TEXT_LINES`, und SAP gibt die Textzeilen in derselben Tabelle zurück, eine Zeile pro Eintrag im Feld `TDLINE`.
- In Peakboard ruft ein Lua-Skript `RFC_READ_TEXT` auf, nachdem `BAPI_PRODORD_GET_DETAIL` Plannummer und Zähler des Vorgangs geliefert hat.

Die SAP-Anbindung ist ein [großes Thema](/de/sap/) in diesem Blog - vor allem, wenn es um Produktion und Produktionsplanung geht. In diesem Artikel sehen wir uns Langtexte an.

Der Begriff "Langtext" bezeichnet ein Muster, das in vielen SAP-Kontexten und Business-Objekten vorkommt. Mit einem Langtext lassen sich zusätzliche Informationen zu einem Objekt speichern, ohne jede Längenbeschränkung. Alle SAP-Module behandeln Langtexte auf dieselbe Weise.

In unserem Beispiel verarbeiten wir Langtexte eines Vorgangs, der zu einem SAP-Fertigungsauftrag gehört. Der Funktionsbaustein, mit dem wir den Text lesen, funktioniert aber für jeden beliebigen Langtext.

## Langtexte in SAP-Fertigungsaufträgen

Die folgenden Screenshots zeigen, wie ein Langtext in SAP aussieht. Wir starten in der Vorgangszeile. Per Doppelklick auf die Textspalte lässt sich der Langtext anzeigen und bearbeiten. Genau diesen Text soll unsere Peakboard-Anwendung herunterladen.

![SAP-Vorgangsübersicht des Fertigungsauftrags 60003912 mit markiertem Langtext-Kennzeichen von Vorgang 0060 für Peakboard](/assets/2024-12-03/010.png)

![SAP-Langtexteditor mit den Anweisungen zur Endprüfung von Vorgang 0060, dem Text, den Peakboard per RFC_READ_TEXT liest](/assets/2024-12-03/020.png)

## Die Peakboard-Anwendung bauen

In einem früheren Artikel haben wir erklärt, wie sich ein [Fertigungsauftrag herunterladen](/de/sap/bapi-prodord-get-detail/) lässt. Dort haben wir `BAPI_PRODORD_GET_DETAIL` verwendet, um eine Liste der Komponenten zu holen, die im Auftrag verwendet werden.

Hier machen wir dasselbe, laden aber statt der Komponenten die Vorgänge herunter. In der Peakboard-Anwendung platzieren wir zwei Textfelder für die Fertigungsauftragsnummer und die Vorgangsnummer und binden sie an zwei Variablen, die wir später verwenden.

![Peakboard Designer mit Textfeldern für Auftrags- und Vorgangsnummer, gebunden an die Variablen OrderNo und OperationNo](/assets/2024-12-03/030.png)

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

![Peakboard-SAP-Datenquelle mit Aufruf von BAPI_PRODORD_GET_DETAIL für die Vorgänge, mit Plannummer und Zähler in der Vorschau](/assets/2024-12-03/040.png)

Uns interessiert nur der Vorgang, den der Benutzer im Textfeld eingegeben hat. Deshalb filtern wir die Vorgangsliste mit einem Dataflow auf genau diesen Vorgang.

![Peakboard-Dataflow mit einem Filterschritt, der nur den Vorgang behält, dessen Nummer zur Variablen OperationNo passt](/assets/2024-12-03/050.png)

Damit haben wir Zugriff auf alle strukturierten Felder des Vorgangs, einschließlich Kurztext und Arbeitsplatz. Aber wie kommen wir an den Langtext des Vorgangs? Die Magie passiert im Refreshed-Skript des Dataflows. Das Refreshed-Skript wird jedes Mal ausgeführt, wenn der Dataflow aktualisiert wird.

## RFC_READ_TEXT: Parameter und Aufruf

Mit dem Funktionsbaustein `RFC_READ_TEXT` lassen sich Langtexte remote herunterladen. Die Verwendung ist allerdings nicht ganz so, wie man es erwarten würde. Wir müssen eine Tabelle namens `TEXT_LINES` mit zwei Attributen sowie einem langen zusammengesetzten Schlüssel füllen, der den Text identifiziert. Werden diese Werte an den Funktionsbaustein geschickt, füllt er die Tabelle mit den Textzeilen des angefragten Textes.
Zu Beginn müssen wir die Tabelle mit diesen Werten füllen:

| Wert | Beschreibung |
| --- | --- |
| `TDOBJECT` | Der Name des abzufragenden Business-Objekts. In unserem Fall ist das `AUFK`, das für den Fertigungsauftrag steht. |
| `TDID` | Der Name des Unterobjekts, das den abzufragenden Text identifiziert. In unserem Fall ist das `AVOT`, der Vorgangstext des Fertigungsauftrags. |
| `TDNAME` | Ein zusammengesetzter Schlüssel. In unserem Fall lautet das Muster `MMMXXXXXXXXXXYYYY`, wobei `MMM` der Mandant ist, `XXXXXXXXXX` die Plannummer des Vorgangs und `YYYY` der Zähler des Vorgangs. |

Der zusammengesetzte Schlüssel wirkt vielleicht seltsam, wenn man mit solchen Schlüsseln nicht vertraut ist, er ist aber tatsächlich leicht zu handhaben. Der Mandant ist fest, und Plannummer und Zähler stehen beide direkt in der Vorgangstabelle zur Verfügung, die der Funktionsbaustein `BAPI_PRODORD_GET_DETAIL` zurückliefert.

![Peakboard-Skript nach dem Neuladen des Dataflows, das den Textschlüssel baut und RFC_READ_TEXT mit Textobjekt AUFK aufruft](/assets/2024-12-03/055.png)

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

## Textobjekt, Text-ID und Textname eines SAP-Langtexts finden

`RFC_READ_TEXT` liest jeden Langtext in SAP, nicht nur Vorgangstexte, solange die drei Schlüsselwerte bekannt sind. Am schnellsten findet man sie in SAP selbst: den Langtext im Texteditor öffnen und **Springen > Kopf** wählen, dann zeigt SAP Textname, Sprache, Text-ID und Textobjekt an. Einige typische Beispiele:

| Langtext | `TDOBJECT` | `TDID` | `TDNAME` |
|---|---|---|---|
| Vorgang eines Fertigungsauftrags | `AUFK` | `AVOT` | Mandant, Plannummer und Vorgangszähler |
| Kopf eines Fertigungsauftrags | `AUFK` | `KOPF` | Mandant und Auftragsnummer |
| Grunddatentext eines Materials | `MATERIAL` | `GRUN` | Materialnummer |

Text-IDs können sich je nach System und Customizing unterscheiden, deshalb lohnt sich vor dem Bau des Aufrufs immer ein Blick in **Springen > Kopf**.

## Ergebnis

Das Video zeigt das Endergebnis. Der Button löst das Neuladen der Datenquelle aus, und der Dataflow wird automatisch angestoßen. Zum Schluss wird im Refreshed-Skript der Langtext aus SAP abgefragt.

![Peakboard-App zeigt den Langtext eines Vorgangs aus einem SAP-Fertigungsauftrag, nachdem Auftrag und Vorgang eingegeben sind](/assets/2024-12-03/result.gif)

## Weitere Artikel zur SAP-Fertigung

Die Vorgangsliste, die den Schlüssel für den Text liefert, kommt aus [BAPI_PRODORD_GET_DETAIL](/de/sap/bapi-prodord-get-detail/), und wie man für solche Fälle eigene RFC-fähige Funktionsbausteine baut, zeigt [der perfekte RFC-Funktionsbaustein für Peakboard](/de/sap/rfc-funktionsbaustein/). Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
