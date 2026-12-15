---
title: "BAPI_PRODORD_GET_DETAIL erklärt mit Beispiel in Peakboard"
description: "BAPI_PRODORD_GET_DETAIL liest Details von SAP-Fertigungsaufträgen wie die Komponenten in Peakboard ein. Mit Parametern, XQL-Aufruf, Screenshots und Download."
date: 2024-02-29 12:00:00 +0200
en_url: /sap/bapi-prodord-get-detail/
tags: sap
image: /assets/2024-02-29/title.png
read_more_links:
  - name: SAP-Fertigung zerlegt - Die Kapazität eines Arbeitsplatzes ermitteln
    url: /de/sap/arbeitsplatzkapazitaet/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
  - name: SAP-Fertigung zerlegt - Die nächsten Aufträge eines Arbeitsplatzes mit der Transaktion COOIS in Peakboard abrufen
    url: /de/sap/coois/
downloads:
  - name: SAPProdOrderGetDetails.pbmx
    url: /assets/2024-02-29/SAPProdOrderGetDetails.pbmx
redirect_from:
  - /de/BAPI-PRODORD-GET-DETAIL-zerlegt-Details-zu-Fertigungsauftraegen-aus-SAP-lesen.html
faq:
  - q: Was liefert BAPI_PRODORD_GET_DETAIL zurück?
    a: "BAPI_PRODORD_GET_DETAIL liefert die Details eines Fertigungsauftrags in getrennten Tabellen: HEADER für den Auftragskopf, POSITION für die Auftragspositionen, SEQUENCE, OPERATION, COMPONENT, TRIGGER_POINT und PROD_REL_TOOL für Fertigungshilfsmittel. Gefüllt werden nur die Tabellen, deren Kennzeichen in der Struktur ORDER_OBJECTS gesetzt ist."
  - q: Welche Parameter braucht BAPI_PRODORD_GET_DETAIL?
    a: "Er braucht die Fertigungsauftragsnummer in NUMBER, mit führenden Nullen auf 12 Stellen, und die Selektionsstruktur ORDER_OBJECTS, in der ein Kennzeichen wie COMPONENTS = 'X' oder OPERATIONS = 'X' die zurückgegebenen Teile des Auftrags auswählt. Der optionale Parameter COLLECTIVE_ORDER liefert auf Wunsch den kompletten Sammelauftrag."
  - q: Wie rufe ich BAPI_PRODORD_GET_DETAIL aus Peakboard auf?
    a: "Peakboard ruft ihn mit einer XQL-Anweisung in einer SAP-Datenquelle auf: EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL' mit NUMBER und einem ORDER_OBJECTS-Kennzeichen unter EXPORTS und der gewünschten Tabelle, zum Beispiel COMPONENT INTO @RETVAL, unter TABLES. Ein Platzhalter wie #[OrderNo]# übernimmt die Auftragsnummer aus einer Variablen."
permalink: /de/sap/bapi-prodord-get-detail/
---
`BAPI_PRODORD_GET_DETAIL` ist ein Standard-BAPI von SAP, das die Details eines Fertigungsauftrags liefert: Der Importparameter `NUMBER` nimmt die Auftragsnummer auf, und die Struktur `ORDER_OBJECTS` legt fest, welche Teile zurückkommen, etwa Kopfdaten, Vorgänge oder Komponenten. In diesem Artikel rufen wir es per XQL aus Peakboard auf und zeigen die Komponenten eines Fertigungsauftrags in einer Tabelle an.

**Kurz gefasst**

- `BAPI_PRODORD_GET_DETAIL` ist ein freigegebener Standard-BAPI, der einen Fertigungsauftrag per RFC liest, sodass kein eigener ABAP-Code nötig ist.
- Die Auftragsnummer kommt mit führenden Nullen auf 12 Stellen in `NUMBER`, und Kennzeichen in `ORDER_OBJECTS` legen fest, welche Teile des Auftrags zurückkommen.
- Die Ergebnisse kommen in getrennten Tabellen wie `HEADER`, `OPERATION` und `COMPONENT`, und nur die markierten Tabellen werden gefüllt.
- In Peakboard ruft eine XQL-Anweisung in der SAP-Datenquelle den BAPI auf, und ein Platzhalter für eine Variable macht die Auftragsnummer dynamisch.

Peakboard harmoniert mit vielem, was rund um die SAP-Fertigung passiert. In diesem Artikel sehen wir uns an, wie wir auf die Komponenten eines Fertigungsauftrags in SAP zugreifen.

Mit *Komponenten* sind die Produkte gemeint, die zur Erfüllung eines Fertigungsauftrags benötigt werden, zum Beispiel:

* Die Teile, aus denen das Zielprodukt gebaut wird.
* Zusätzliche Artikel, die mit in den Karton gepackt werden (etwa eine Anleitung).

Materialien können optional an einen bestimmten Vorgang im Fertigungsauftrag gebunden sein.

Nachdem wir den Fertigungsauftrag in SAP aufgerufen haben (Transaktion `CO03`), sehen wir uns die Komponenten über den Komponenten-Button an.

![SAP-Fertigungsauftrag 60003912 für Material P-110 mit markiertem Komponenten-Button, der Auftrag, den Peakboard liest](/assets/2024-02-29/005.png)

In der Regel lösen die benötigten Komponenten weitere logistische Prozesse aus (etwa das Material aus dem Lager holen und für die Montage bereitstellen).

![SAP-Komponentenübersicht des Fertigungsauftrags 60003912 mit sieben Komponenten wie Pump Casing, später in Peakboard gelesen](/assets/2024-02-29/010.png)

## BAPI_PRODORD_GET_DETAIL: Parameter und Rückgabetabellen

`BAPI_PRODORD_GET_DETAIL` nimmt die Auftragsnummer und eine Selektionsstruktur entgegen und liefert die ausgewählten Teile des Auftrags in getrennten Tabellen. Das sind die Importparameter:

| Parameter | Bedeutung |
|---|---|
| `NUMBER` | Fertigungsauftragsnummer, mit führenden Nullen auf 12 Stellen |
| `COLLECTIVE_ORDER` | Optional: den kompletten Sammelauftrag zurückgeben |
| `ORDER_OBJECTS` | Die Kennzeichen `HEADER`, `POSITIONS`, `SEQUENCES`, `OPERATIONS`, `COMPONENTS`, `PROD_REL_TOOLS`, `TRIGGER_POINTS` und `SUBOPERATIONS` wählen aus, was zurückkommt |

Und das sind die Tabellen, die er zurückgibt:

| Tabelle | Inhalt |
|---|---|
| `HEADER` | Auftragskopfdaten |
| `POSITION` | Auftragspositionen |
| `SEQUENCE` | Folgen |
| `OPERATION` | Vorgänge |
| `TRIGGER_POINT` | Auslösepunkte |
| `COMPONENT` | Komponenten |
| `PROD_REL_TOOL` | Fertigungshilfsmittel |

Die Details dahinter sehen so aus:

Der RFC-Funktionsbaustein `BAPI_PRODORD_GET_DETAIL` fragt Informationen zu einem Fertigungsauftrag in SAP ab. Er ist ein Standard-BAPI (Business Application Programming Interface) und in jedem SAP-System verfügbar, in dem das Fertigungsmodul aktiv ist.

Der folgende Screenshot zeigt den Funktionsbaustein in der Transaktion `SE37`. Dort lassen sich alle nötigen Details zum Funktionsbaustein nachlesen.
Im Screenshot ist zu sehen, dass dieser Funktionsbaustein zwei Importparameter hat, die für uns relevant sind.
* `NUMBER` ist die Nummer des Fertigungsauftrags.
* `ORDER_OBJECTS` ist eine Struktur, die festlegt, welche Teile des Auftrags in der Antwort auf den Aufruf enthalten sein sollen.

![Importparameter NUMBER und ORDER_OBJECTS von BAPI_PRODORD_GET_DETAIL in SE37, die Peakboard im XQL-Aufruf füllt](/assets/2024-02-29/020.png)

Sehen wir uns die Struktur `ORDER_OBJECTS` genauer an. Sie enthält eine Liste von Elementen, aus denen wir diejenigen auswählen, die in der Antwort enthalten sein sollen. Weil uns die Komponenten interessieren, wählen wir das Attribut `COMPONENTS` der Struktur aus.

Der Funktionsbaustein arbeitet so, um die Komplexität des Aufrufs gering zu halten. Interessiert sich der Aufrufer zum Beispiel nicht für die Kopfdaten, lassen wir `HEADER` einfach weg. Dadurch läuft der Aufruf deutlich schneller, weil unnötige interne Datenbankabfragen entfallen.

![SAP-Struktur BAPI_PP_ORDER_OBJECTS mit markiertem Kennzeichen COMPONENTS, das Peakboard für die Komponenten auf X setzt](/assets/2024-02-29/030.png)

Weiter zum Tabellenbereich. Der Aufruf liefert mehrere Tabellen zurück. Uns interessiert nur die Tabelle `COMPONENTS`.

![Reiter Tabellen von BAPI_PRODORD_GET_DETAIL in SE37 mit der markierten Tabelle COMPONENT, die Peakboard einliest](/assets/2024-02-29/040.png)

Jetzt, da wir wissen, wie der Funktionsbaustein bedient wird, welche Attribute zu füllen sind und was zurückkommt, bauen wir eine XQL-Anweisung, die den BAPI aufruft. Hier ist die XQL-Anweisung:

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORD_GET_DETAIL'
   EXPORTS
      NUMBER = '000060003912',
      ORDER_OBJECTS-COMPONENTS = 'X'
   TABLES
      COMPONENT
      INTO @RETVAL;
{% endhighlight %}

Wenn wir den Aufruf später in der Peakboard-Anwendung verwenden, ersetzen wir die feste Auftragsnummer durch eine Variable, damit die Auftragsnummer dynamisch übergeben wird.

## BAPI_PRODORD_GET_DETAIL aus einer Peakboard-App aufrufen

Für die Peakboard-App legen wir ein Textfeld, einen Button und eine Tabelle an, die das Ergebnis des BAPI-Aufrufs anzeigt.

![Peakboard-Designer-Screen mit Textfeld für die Auftragsnummer, einem Lade-Button und einer Tabelle der Auftragskomponenten](/assets/2024-02-29/045.png)

Im eigentlichen XQL steckt der Platzhalter `#[OrderNo]#`. So wird der Wert aus dem Inhalt der Variablen `OrderNo` übernommen. Der Reload-Status steht auf Manual, weil es keinen Sinn ergibt, dass die Datenquelle automatisch läuft. Sie soll nur durch den Code hinter dem Button ausgelöst werden.

![Peakboard-SAP-Datenquelle mit manuellem Neuladen, dem XQL-Aufruf von BAPI_PRODORD_GET_DETAIL und der Variablen OrderNo](/assets/2024-02-29/050.png)

Werfen wir einen Blick auf das Building-Block-Skript hinter dem Button. Es schreibt den Wert des Textfelds (den der Benutzer eingegeben hat) in die Variable und stößt dann ein Neuladen an.

![Peakboard-Bausteine hinter dem Lade-Button, die die Variable OrderNo aus dem Textfeld setzen und die Daten neu laden](/assets/2024-02-29/060.png)

## Ergebnis und Fazit

Die folgende Aufzeichnung zeigt die Peakboard-App in Aktion. Wie wir in diesem Artikel gesehen haben, braucht es nur wenige Schritte, um den Funktionsbaustein auszuführen und das Ergebnis sauber zu verarbeiten. Viele SAP-Standardfunktionsbausteine sind eher kompliziert, dieser hier ist aber einfach zu bedienen und zu handhaben.

![Peakboard-App lädt die Komponenten eines Fertigungsauftrags aus SAP, nachdem eine Auftragsnummer eingegeben wurde](/assets/2024-02-29/result.gif)

## Weitere Artikel zur SAP-Fertigung

Die Langtexte der Vorgänge, die dieser BAPI liefert, liest [RFC_READ_TEXT](/de/sap/rfc-read-text/), und den Weg zurück nach SAP, die Rückmeldung eines Vorgangs, zeigt unser Artikel zur [Rückmeldung von Fertigungsaufträgen](/de/sap/rueckmeldung-fertigungsauftrag/). Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
