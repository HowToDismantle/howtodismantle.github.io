---
title: "MI05 in SAP erklärt und mit Peakboard umgesetzt"
description: "MI05 in SAP ändert die Zählung eines Inventurbelegs. Wir ersetzen die Transaktion durch eine Tablet-App in Peakboard, die mit BAPI_MATPHYSINV_COUNT bucht."
date: 2025-09-16 03:00:00 +0000
en_url: /sap/mi05/
tags: sap usecase
image: /assets/2025-09-16/title.png
image_header: /assets/2025-09-16/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
downloads:
  - name: SAPInventory.pbmx
    url: /assets/2025-09-16/SAPInventory.pbmx
redirect_from:
  - /de/Weil-niemand-MI05-mag-So-gelingt-die-SAP-Inventur.html
permalink: /de/sap/mi05/
---

MI05 ist in SAP die Transaktion zum Ändern der Zählung eines Inventurbelegs, in der Lagermitarbeiter die gezählte Menge jeder Position von Hand erfassen oder korrigieren. In diesem Artikel ersetzen wir sie durch eine Tablet-App in Peakboard, die den Beleg mit `BAPI_MATPHYSINV_GETDETAIL` liest und die Zählung mit `BAPI_MATPHYSINV_COUNT` bucht.

Auf diesem Blog haben wir schon viele verschiedene Wege gezeigt, [SAP mit Peakboard zu integrieren](/de/sap/). In diesem Artikel sehen wir uns die [Inventurkomponente](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/1e61bd534f22b44ce10000000a174cb4.html) von SAP an. Mit ihr zählen Lagermitarbeiter die Bestände körperlich und erfassen die Zahlen anschließend in SAP.

Früher mussten die Werker für die Inventurzählung Papierlisten mit sich herumtragen. Und sobald sie mit dem Zählen fertig waren, mussten sie die Zahlen von Hand in SAP eintippen. Mit Peakboard können wir dagegen eine moderne, tabletbasierte Anwendung bauen, die die Zählergebnisse direkt in SAP erfasst. So läuft der gesamte Ablauf papierlos und deutlich schlanker.

## Die SAP-Seite

So sieht ein Inventurbeleg in SAP aus:
![SAP Change Physical Inventory Document 100000007 für Werk 1000 mit drei Materialpositionen, abgelöst durch eine Peakboard-App](/assets/2025-09-16/sap-inventory-document-mi05.png)

Normalerweise erfassen die Lagermitarbeiter nach der Inventurzählung die neuen Zahlen manuell mit der Transaktion `MI05` im passenden Inventurbeleg. Unsere Peakboard-Anwendung ersetzt den Schritt über `MI05` und übermittelt die Zählergebnisse direkt an SAP.

### Inventur-BAPIs

SAP stellt eine Reihe von BAPIs zur Bearbeitung von Inventurbelegen bereit:
* `BAPI_MATPHYSINV_GETDETAIL` liefert alle Positionen eines Inventurbelegs.
* `BAPI_MATPHYSINV_COUNT` ändert einen Inventurbeleg.
* `BAPI_TRANSACTION_COMMIT` schreibt die Änderungen an einem Inventurbeleg fest.

Sehen wir uns die XQL-Anweisungen an, mit denen wir diese BAPIs aufrufen.

Für `BAPI_MATPHYSINV_GETDETAIL` übergeben wir Inventurnummer und Geschäftsjahr, um den gewünschten Inventurbeleg festzulegen:

| Parameter       | Beschreibung                               |
|-----------------|--------------------------------------------|
| `PHYSINVENTORY` | Die Inventurnummer.
| `FISCALYEAR` | Das Geschäftsjahr.

Außerdem geben wir an, dass wir nur die Tabelle `ITEMS` abrufen möchten.

{% highlight test %}
EXECUTE FUNCTION 'BAPI_MATPHYSINV_GETDETAIL'
   EXPORTS
      PHYSINVENTORY = '0100000004',
      FISCALYEAR = '2025'
   TABLES
      ITEMS INTO @RETVAL
{% endhighlight %}

Für `BAPI_MATPHYSINV_COUNT` übergeben wir die folgenden Parameter, damit SAP den richtigen Inventurbeleg findet:

| Parameter       | Beschreibung                               |
|-----------------|--------------------------------------------|
| `PHYSINVENTORY` | Die Inventurnummer.
| `FISCALYEAR` | Das Geschäftsjahr.
| `COUNT_DATE` | Das Datum, an dem die Inventurzählung durchgeführt wurde.

Zusätzlich übergeben wir eine Tabelle `ITEMS` mit den aktualisierten Zählmengen. Jede Zeile enthält die folgenden Spalten:

| Spalte     | Beschreibung         |
|------------|----------------------|
| `ITEM`       | Die Positionsnummer. |
| `MATERIAL`   | Die Materialnummer.  |
| `ENTRY_QNT`  | Die gezählte Menge.  |
| `ENTRY_UOM`  | Die Mengeneinheit.   |

Danach rufen wir `BAPI_TRANSACTION_COMMIT` auf, um die Änderungen festzuschreiben.

Hier eine Beispielabfrage in XQL. Das Beispiel enthält nur eine einzige Position in der Tabelle `ITEMS`; später bauen wir ein Skript, das die Tabellenzeilen dynamisch erzeugt und so mit beliebig vielen Positionen zurechtkommt.

{% highlight test %}
EXECUTE FUNCTION 'BAPI_MATPHYSINV_COUNT'
   EXPORTS
      PHYSINVENTORY = '0100000004',
      FISCALYEAR = '2025',
      COUNT_DATE = '20250824'
   TABLES
      ITEMS = ((ITEM, MATERIAL, ENTRY_QNT, ENTRY_UOM),
         ('002', '100-120', '51', 'ST')),
   RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
{% endhighlight %}


## Die Peakboard-Anwendung bauen

Jetzt bauen wir die Peakboard-Anwendung.

### Überblick

Zunächst ein Überblick darüber, wie die Anwendung funktioniert.

![Animierte Peakboard-App SAP Inventory lädt Inventurbeleg 0100000008 für 2025, ändert Zählmengen und sendet mit Submit Count](/assets/2025-09-16/result.gif)

1. Der Benutzer gibt Inventurnummer und Jahr des Inventurbelegs ein, der bearbeitet werden soll.
1. Der Benutzer tippt auf den Button *Load Document*.
1. Die Anwendung holt mit `BAPI_MATPHYSINV_GETDETAIL` die Daten des angegebenen Inventurbelegs.
1. Die Anwendung zeigt jede Position des Inventurbelegs an, damit der Benutzer die Bestandszahlen aktualisieren kann.
1. Der Benutzer aktualisiert die Bestandszahlen.
1. Der Benutzer tippt auf den Button *Submit Count*.
1. Die Anwendung übermittelt die neuen Bestandszahlen mit `BAPI_MATPHYSINV_COUNT` und `BAPI_TRANSACTION_COMMIT` an SAP.
1. Die Anwendung zeigt die Antwortmeldung von SAP an.


### Die Oberfläche
Für die Oberfläche legen wir zunächst ein paar einfache Controls auf die Arbeitsfläche:
* Eine Textbox für die Inventurnummer.
* Eine Textbox für das Geschäftsjahr.
* Einen Button, der den Beleg anhand der eingegebenen Inventurnummer und des Geschäftsjahrs lädt.

Danach platzieren wir eine Styled List in der Mitte des Bildschirms. Sie zeigt alle Positionen des Inventurbelegs an, macht die Daten leicht überschaubar und bietet den Lagermitarbeitern ein vertrautes Layout.

![Peakboard-Designer-Bildschirm SAP Inventory mit Feldern für Inventur und Jahr, Load-Document-Button und Styled-List-Vorlage](/assets/2025-09-16/peakboard-inventory-app-overview.png)

Die Styled List ist an eine Variablenliste gebunden. Diese Variablenliste enthält die Positionen, die die Anwendung gerade bearbeitet.

Außerdem verwenden wir drei skalare Variablen, die in die XQL-Anweisungen einfließen (ein Muster, das von anderen SAP-Anwendungen hier auf dem Blog bekannt sein dürfte). Über diese Variablen können wir Inventurnummer, Geschäftsjahr und den dynamischen Tabelleninhalt ändern, ohne die XQL-Anweisung umschreiben zu müssen.

![Peakboard-Variablenliste InventoryCountList mit den Spalten ItemNo, MaterialNo, StorageLocation, Unit und Count](/assets/2025-09-16/peakboard-variable-list-configuration.png)


### Den Inventurbeleg aus SAP holen

Um den Inventurbeleg abzufragen, verwenden wir eine Standard-SAP-Datenquelle, die mit der XQL-Abfrage `BAPI_MATPHYSINV_COUNT` von oben konfiguriert ist.

Mit Platzhaltern halten wir die Abfrage dynamisch, sodass sie die jeweils vom Benutzer eingegebene Inventurnummer und das Geschäftsjahr verwendet. Die Textboxen sind an Variablen gebunden, und diese Variablen werden beim Aktualisieren der Datenquelle in die XQL-Anweisung eingesetzt.

![Peakboard-SAP-Datenquelle InventoryList ruft BAPI_MATPHYSINV_GETDETAIL mit Platzhaltern MyInventoryNo und MyFiscalYear auf](/assets/2025-09-16/peakboard-sap-data-source-configuration.png)

Im Refresh-Skript durchlaufen wir die Rohdaten aus SAP, kopieren die benötigten Felder in die Variablenliste und nutzen diese Liste als Backend für die Oberfläche. So bleibt die Oberfläche reaktionsschnell, und der Benutzer kann die Zählmengen direkt in der Liste bearbeiten.

![Peakboard-Refreshed-Skript von InventoryList kopiert ENTRY_QNT, ITEM, MATERIAL, STGE_LOC und BASE_UOM in InventoryCountList](/assets/2025-09-16/peakboard-inventory-refresh-script.png)

Der Button *Load Document* stößt ein Aktualisieren der dynamischen Datenquelle an. Beim Antippen werden die Platzhalter durch die aktuellen Variablenwerte ersetzt, und die Anwendung holt die neuesten Daten aus SAP.

![Peakboard-Designer-Schaltfläche Load Document mit Tapped-Skript, das nur den Baustein reload list InventoryList enthält](/assets/2025-09-16/peakboard-load-document-button-script.png)

### Die Zählergebnisse an SAP übermitteln

Wie bereits erwähnt, übermitteln wir die Zählergebnisse mit `BAPI_MATPHYSINV_COUNT` und schließen die Änderung anschließend mit `BAPI_TRANSACTION_COMMIT` ab. Die XQL-Anweisung steckt in einer Standard-SAP-Datenquelle.

Die XQL-Abfrage enthält Platzhalter für Inventurnummer und Geschäftsjahr. Dazu kommt der Platzhalter `CountTablePayload`, der die aktualisierten Zeilen der Tabelle `ITEMS` enthält (dazu gleich mehr). So bleibt das Skript flexibel, egal wie viele Positionen der Inventurbeleg enthält.

{% highlight test %}
EXECUTE FUNCTION 'BAPI_MATPHYSINV_COUNT'
   EXPORTS
      PHYSINVENTORY = '#[MyInventoryNo]#',
      FISCALYEAR = '#[MyFiscalYear]#',
      COUNT_DATE = '20250824'
   TABLES
      ITEMS = ((ITEM, MATERIAL, ENTRY_QNT, ENTRY_UOM),
         #[CountTablePayload]#),
      RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
{% endhighlight %}

![Peakboard-SAP-Datenquelle InventoryCountSubmit ruft BAPI_MATPHYSINV_COUNT mit CountTablePayload und danach den Commit auf](/assets/2025-09-16/peakboard-bapi-count-data-source.png)

Der Button *Submit* durchläuft die Variablenliste und wandelt sie in eine XQL-taugliche Zeichenkette um. Diese Zeichenkette wird in der Variablen `CountTablePayload` gespeichert. Wird die Datenquelle ausgelöst, ersetzt die erzeugte Zeichenkette den Platzhalter, sodass der richtige SAP-Aufruf abgeschickt wird.

![Peakboard-Tapped-Skript von Submit Count baut aus InventoryCountList die Variable CountTablePayload, lädt dann neu](/assets/2025-09-16/peakboard-submit-count-script.png)

Im Refresh-Ereignis verarbeiten wir die Tabelle `RETURN`, lesen die Statusmeldung aus und zeigen sie dem Benutzer an. So sieht der Benutzer sofort, ob die Übermittlung erfolgreich war oder nicht.

![Peakboard-Refreshed-Skript von InventoryCountSubmit zeigt die SAP-Spalte MESSAGE fünf Sekunden als Info-Benachrichtigung](/assets/2025-09-16/peakboard-inventory-return-processing.png)


## Ergebnis und Fazit

Wir haben gezeigt, wie wir einen Inventurbeleg aus SAP abfragen und neue Zahlen zurück ins System schreiben. Sehen wir uns das Demovideo noch einmal an. Dabei gilt: Das ist nur ein einfaches Beispiel. Eine produktionsreife Lösung bräuchte zusätzliche Funktionen, um die Anwendung robuster zu machen, zum Beispiel:
- Materialkurztext zusätzlich zur Materialnummer.
- Eine Wertehilfe zur Auswahl des Inventurbelegs.
- Bessere Prüfungen, ob der Benutzer alle Texteingaben korrekt ausgefüllt hat.
- Eine saubere Behandlung von Fehlermeldungen, statt sie nur anzuzeigen.

![Animierte Peakboard-App SAP Inventory lädt Inventurbeleg 0100000008 für 2025, ändert Zählmengen und sendet mit Submit Count](/assets/2025-09-16/result.gif)
