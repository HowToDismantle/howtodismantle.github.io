---
title: "SAP-Rückmeldungen asynchron mit Hub Flows verarbeiten (Hub Flows IV)"
seo_title: "SAP-Rückmeldungen asynchron mit Hub Flows verarbeiten"
description: "Eine Hub-Liste als Warteschlange: Peakboard-Apps legen SAP-Rückmeldungen dort ab, und ein Hub Flow schickt sie asynchron an SAP, sodass keine verloren geht."
date: 2025-09-24 00:00:00 +0000
en_url: /peakboard-hub/hub-flows/sap-confirmation-processing/
tags: hubflows sap
image: /assets/2025-09-24/title.png
image_header: /assets/2025-09-24/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Hub Flows
    url: /de/peakboard-hub/hub-flows/
downloads:
  - name: SAPProdOrderConfQueueing.pbfx
    url: /assets/2025-09-24/SAPProdOrderConfQueueing.pbfx
redirect_from:
  - /de/Hub-Flows-IV-Peakboard-Flows-in-der-Produktion-Asynchrone-Verarbeitung-von-SAP-Rueckmeldungen.html
permalink: /de/peakboard-hub/hub-flows/sap-rueckmeldungen/
---
Eine Hub-Liste kann als Nachrichtenwarteschlange dienen: Die Peakboard-Anwendung legt jede Auftragsrückmeldung in der Liste ab, und ein Hub Flow schickt die Einträge im Hintergrund nacheinander an [SAP](/de/sap/), sodass der Werker nie auf SAP wartet und keine Rückmeldung verloren geht, wenn SAP nicht erreichbar ist. Im vierten Teil unserer Reihe zu [Hub Flows](/de/peakboard-hub/hub-flows/) bauen wir Warteschlange, Flow und Bereitstellung.

In diesem Teil unserer [Hub-Flows-Serie](/de/peakboard-hub/hub-flows/) sehen wir uns ein weiteres gängiges Entwurfsmuster an: eine Message Queue, die Nachrichten asynchron versendet. Als Voraussetzung sollten die [Grundlagen der Hub Flows](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) bekannt sein.

## Was ist eine Message Queue?

Eine [Message Queue](https://www.ibm.com/think/topics/message-queues) nimmt Nachrichten von Produzenten entgegen. Sie speichert die Nachrichten zwischen, bevor sie sie an ihr eigentliches Ziel weiterschickt.

Ein Beispiel dafür, wie sich eine Message Queue mit Peakboard nutzen lässt:
1. Ein Anwender meldet in einer Peakboard-Anwendung einen Auftrag zurück.
1. Die Peakboard-Anwendung schickt die Auftragsrückmeldung an eine Hub-Liste, die als Message Queue dient.
1. Ein Hub Flow durchläuft die Auftragsrückmeldungen in der Hub-Liste, verarbeitet jede einzelne und sendet sie an das ERP-System des Unternehmens.

Natürlich geht genau dasselbe auch ohne Message Queue und mit weniger Schritten:
1. Ein Anwender meldet in einer Peakboard-Anwendung einen Auftrag zurück.
1. Die Peakboard-Anwendung schickt die Auftragsrückmeldung direkt an das ERP-System des Unternehmens.

Warum also überhaupt eine Message Queue?

### Blockieren vermeiden

Der wichtigste Grund für eine Message Queue ist, dass die Peakboard-Anwendung nicht blockiert wird. Schickt die Anwendung eine Auftragsrückmeldung direkt (synchron) an das ERP-System, muss sie warten, bis das ERP-System den Auftrag verarbeitet und geantwortet hat. Solange die Peakboard-Anwendung auf das ERP-System wartet, kann sie nichts anderes tun. Sie ist *blockiert*.

Schickt die Peakboard-Anwendung die Auftragsrückmeldung dagegen an eine Message Queue, muss sie nur warten, bis die Queue die Rückmeldung gespeichert hat (und bei einer Hub-Liste geht das sehr schnell). Sobald die Message Queue die Nachricht gespeichert hat, kann die Peakboard-Anwendung weiterarbeiten.

### Fehler automatisch behandeln

Ein weiterer Grund für eine Message Queue: Der Hub Flow kann sich um alle Probleme kümmern, wenn eine Nachricht nicht angenommen wird. Ist zum Beispiel das Ziel (etwa ein ERP-System) nicht erreichbar oder lässt sich die Nachricht aus anderen Gründen nicht verarbeiten (z. B. weil der Auftrag gesperrt ist), wollen wir die Nachricht nach einer Weile erneut senden.

Normalerweise müsste unsere Peakboard-Anwendung solche unerwarteten Ereignisse und Fehlerfälle selbst behandeln. Mit einer Message Queue muss sich die Peakboard-Anwendung darum überhaupt nicht kümmern. Sobald die Anwendung die Nachricht an die Queue geschickt hat, ist sie nicht mehr dafür zuständig. Ab dann ist es Aufgabe des Hub Flows, die Nachricht an das ERP-System zu senden, Fehler zu behandeln und die Nachricht bei Bedarf erneut zu senden.


## Ein Beispiel

Jetzt bauen wir ein Beispiel. Angenommen, es gibt eine Peakboard-Anwendung, die Auftragsrückmeldungen direkt an ein SAP-System sendet.

Unsere Aufgabe sieht so aus:
1. Eine Hub-Liste (Message Queue) anlegen, an die die Anwendung die Rückmeldungen stattdessen schicken kann.
1. Einen Hub Flow anlegen, der alle unverarbeiteten Nachrichten in der Hub-Liste durchläuft und an SAP sendet.

Mehr Details dazu, wie eine Auftragsrückmeldung an SAP gesendet wird, stehen in unserem [Artikel über SAP-Auftragsrückmeldungen](/de/sap/rueckmeldung-fertigungsauftrag/). Wir verwenden dieselben Techniken, die dort beschrieben sind. Im Mittelpunkt dieses Artikels steht aber der Hub Flow.

## Die Message Queue anlegen

Wir legen eine neue [Hub-Liste](https://help.peakboard.com/hub/Lists/en-hub_new-list.html) an, die als unsere Message Queue dient. Unsere Nachrichten sind SAP-Auftragsrückmeldungen. Deshalb fügen wir der Hub-Liste die folgenden Spalten hinzu:

| Spalte | Beschreibung |
| ------ | ----------- |
| `ConfirmationNo`| Rückmeldenummer, die den Fertigungsauftrag identifiziert.
| `YieldQuantity` | Menge der Gutstücke in der Rückmeldung.
| `ScrapQuantity` | Menge der Ausschussstücke in der Rückmeldung.
| `MachineTime`   | Die Maschinenzeit, die für die Fertigung der Teile benötigt wurde.
| `State`         | Status der Rückmeldung: `N` (neu), `D` (erledigt) oder `E` (Fehler).
| `Message`       | Antwortmeldung von SAP, falls die Rückmeldung gesendet wurde.

Die letzten beiden Spalten (`State` und `Message`) haben mit der Auftragsrückmeldung selbst nichts zu tun. Unser Hub Flow nutzt sie, um festzuhalten, welche Nachrichten bereits verarbeitet wurden, und um dem Anwender Statusinformationen zu geben.

Der folgende Screenshot zeigt, wie diese Liste aussehen könnte. Sie enthält zwei Rückmeldungen: Eine wurde vom Flow erfolgreich verarbeitet (`State = D`), bei der anderen ist ein Fehler aufgetreten (`State = E`).

![Peakboard-Hub-Liste SAPConfirmations mit zwei Zeilen: eine mit State D gespeichert, eine mit State E und SAP-Fehlermeldung](/assets/2025-09-24/peakboard-hub-list-confirmations-status.png)

## Den Hub Flow bauen

Jetzt bauen wir den Hub Flow. Dazu legen wir ein neues Hub-Flow-Projekt an.

### Die Datenquelle für die Hub-Liste hinzufügen
Als Nächstes fügen wir eine Datenquelle für unsere Hub-Liste hinzu. Wir verwenden den Filter `State ~= D`. Damit enthält die Datenquelle alle Zeilen der Hub-Liste, deren `State` nicht `D` ist.

Anders gesagt: Die Datenquelle enthält alle Zeilen mit dem `State` `N` (neue Rückmeldungen, die der Flow noch nicht angefasst hat) oder `E` (Rückmeldungen, deren Verarbeitung der Flow versucht hat, die aber mit einem Fehler endete). So enthält die Datenquelle nur Auftragsrückmeldungen, die wir noch verarbeiten müssen.

![Peakboard-Hub-Datenquelle OpenConfirmations auf SAPConfirmations mit Filter State ~= D und einer Vorschau mit zwei Zeilen](/assets/2025-09-24/peakboard-hub-flow-data-source-filter.png)


### Variablen anlegen
Wir legen vier neue Variablen an, die wir in unserer SAP-XQL-Anweisung verwenden:
* `ConfirmationNo`
* `YieldQuantity`
* `ScrapQuantity`
* `MachineTime`

![Peakboard-Hub-Flow-Variablen ConfirmationNo, MachineTime, ScrapQuantity und YieldQuantity mit geöffnetem Dialog Edit variable](/assets/2025-09-24/peakboard-hub-flow-confirmation-variables.png)

### Die SAP-Datenquelle anlegen
Jetzt legen wir unsere SAP-Datenquelle an. Über diese Datenquelle senden wir die Auftragsrückmeldungen an SAP.

Wir hinterlegen in der Datenquelle die folgende XQL-Anweisung. Sie enthält Platzhalter für die Variablen, die wir angelegt haben.
Außerdem speichern wir die Tabelle `DETAIL_RETURN`. Sie enthält den Antwortstatus und die Meldung von SAP, die wir später brauchen.

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORDCONF_CREATE_TT'
   TABLES
      TIMETICKETS = ((CONF_NO, YIELD, SCRAP, CONF_ACTIVITY2, CONF_ACTI_UNIT2, CONF_TEXT),
         ('#[ConfirmationNo]#', '#[YieldQuantity]#', '#[ScrapQuantity]#', 
            '#[MachineTime]#', 'H', 'Submitted by Peakboard')),
      DETAIL_RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
{% endhighlight %}

![Peakboard-Dialog Edit SAP data für SAPSendConfirmation mit XQL, das BAPI_PRODORDCONF_CREATE_TT und den Commit aufruft](/assets/2025-09-24/peakboard-hub-flow-sap-data-source.png)



### Das Skript zur Verarbeitung der Rückmeldungen schreiben

Zum Schluss schreiben wir das Building-Blocks-Skript, das die Rückmeldungen in der Hub-Liste verarbeitet:

![Peakboard-Funktion ProcessConfirmations durchläuft OpenConfirmations in Building Blocks und setzt pro Zeile State D oder E](/assets/2025-09-24/peakboard-hub-flow-confirmation-script.png)

So funktioniert das Skript:
1. Es durchläuft jede Zeile in unserer Datenquelle für die Hub-Liste. (Die Datenquelle filtert ja bereits auf die Rückmeldungen, die wir noch verarbeiten müssen.) Für jede Zeile:
    1. Unsere vier Variablen werden auf die Werte der Zeile gesetzt.
    1. Die SAP-Datenquelle wird neu geladen, damit der XQL-Befehl ausgeführt und die Auftragsrückmeldung an SAP gesendet wird.
    1. Der Antwortstatus von SAP wird geprüft:
        * Ist der Status `I`, war die Auftragsrückmeldung erfolgreich. Der State der Zeile in der Hub-Liste wird auf `D` gesetzt, für *done* (erledigt). Anschließend wird die Message der Zeile auf die Antwortmeldung von SAP gesetzt.
        * Andernfalls ist die Auftragsrückmeldung fehlgeschlagen. Der State der Zeile in der Hub-Liste wird auf `E` gesetzt, für *error* (Fehler). Anschließend wird die Message der Zeile auf die Antwortmeldung von SAP gesetzt.

## Den Flow deployen

Jetzt deployen wir unseren Flow. Wir fügen einen periodischen Trigger hinzu und stellen ihn auf 60 Sekunden. Damit wird der Flow automatisch alle 60 Sekunden ausgeführt.

Als Nächstes fügen wir zwei Schritte hinzu, die bei jeder Ausführung des Flows laufen:
1. Die Datenquelle `OpenConfirmations` neu laden. Damit wird unsere Datenquelle für die Hub-Liste aktualisiert, sodass wir die neuesten Daten haben.
1. Unsere Funktion zur Verarbeitung der Liste ausführen.

![Peakboard Hub Flow ProcessConfirmations mit Trigger Periodic alle 60 Sekunden, Reload von OpenConfirmations und Run function](/assets/2025-09-24/peakboard-hub-flow-periodic-trigger-steps.png)

Danach deployen wir unseren Flow auf eine Hub-Instanz. Wie zu sehen ist, läuft unser Flow jetzt regelmäßig:

![Seite Flows im Peakboard Hub für ProcessConfirmations mit grünen Schritten Periodic 60 sec, LoadList und RunFunction](/assets/2025-09-24/peakboard-hub-flow-execution-status.png)


## Ergebnis und Fazit

Der folgende Screenshot zeigt unsere Hub-Liste nach der ersten Ausführung des Flows. Eine der Rückmeldungen wurde erfolgreich an SAP übermittelt, bei der anderen ist ein Fehler aufgetreten (der Flow versucht es bei seiner nächsten Ausführung automatisch erneut).

![Peakboard-Hub-Liste SAPConfirmations mit zwei Zeilen: eine mit State D gespeichert, eine mit State E und SAP-Fehlermeldung](/assets/2025-09-24/peakboard-hub-list-confirmations-status.png)

Um unser Beispiel einfach zu halten, haben wir keine aufwendige Fehlerbehandlung eingebaut; fehlgeschlagene Auftragsrückmeldungen senden wir einfach endlos erneut. Eine mögliche Verbesserung wäre also ein Zähler, der festhält, wie oft das Senden einer Auftragsrückmeldung an SAP fehlgeschlagen ist. Schlägt ein Auftrag zehnmal fehl, geben wir auf und schicken eine E-Mail-Benachrichtigung an eine zuständige Person. Eine weitere Verbesserung wäre, bei jedem auftretenden Fehler eine E-Mail zu verschicken.

Wer das grundlegende Entwurfsmuster einmal verstanden hat, kann es beliebig erweitern!
