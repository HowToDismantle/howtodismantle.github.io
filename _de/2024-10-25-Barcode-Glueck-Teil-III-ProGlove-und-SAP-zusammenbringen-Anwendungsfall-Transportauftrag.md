---
title: "ProGlove und SAP verbinden am Beispiel Transportauftrag"
description: "Ein kompletter Anwendungsfall mit ProGlove und SAP: Der Werker arbeitet einen SAP-Transportauftrag per Scan ab, Peakboard bestätigt jeden Schritt am Scanner."
date: 2024-10-25 12:00:00 +0200
en_url: /hardware/proglove/sap-transfer-order/
tags: hardware mqtt
image: /assets/2024-10-25/title.png
read_more_links:
  - name: Barcode-Glück - Teil I - ProGlove-Scanner in Peakboard integrieren
    url: /de/hardware/proglove/scanner-einbinden/
  - name: Barcode-Glück - Teil II - Rückmeldung an ProGlove-Scanner senden
    url: /de/hardware/proglove/scanner-feedback/
  - name: ProGlove-Dokumentation (Englisch)
    url: https://docs.proglove.com/en/connect-gateway-to-your-network-using-mqtt-integration.html
downloads:
  - name: SAPProGloveTransferOrder.pbmx
    url: /assets/2024-10-25/SAPProGloveTransferOrder.pbmx
redirect_from:
  - /de/Barcode-Glueck-Teil-III-ProGlove-und-SAP-zusammenbringen-Anwendungsfall-Transportauftrag.html
permalink: /de/hardware/proglove/sap-transportauftrag/
---
Ein SAP-Transportauftrag weist das Lager an, Ware von einem Lagerplatz an einen anderen zu bringen, und mit ProGlove-Scannern und Peakboard kann ein Werker ihn komplett per Scan abarbeiten. Im dritten Teil unserer [ProGlove](/de/hardware/proglove/)-Reihe lesen wir den Transportauftrag aus [SAP](/de/sap/), führen den Werker mit Rückmeldungen am Scanner durch jede Position und quittieren den Auftrag in SAP.

In [Teil eins](/de/hardware/proglove/scanner-einbinden/) und [Teil zwei](/de/hardware/proglove/scanner-feedback/) unserer kleinen ProGlove-Serie haben wir die Grundlagen besprochen, wie sich ProGlove-Scanner in Peakboard-Anwendungen einbinden lassen. Wir haben sowohl den USB- als auch den MQTT-Modus genutzt, um das Scan-Ereignis und die zugehörigen Metadaten zu erhalten. Außerdem haben wir uns angesehen, wie wir dem Werker am Scanner Rückmeldung geben können, etwa über ein Licht in verschiedenen Farben und über ein kleines Display, das am Scanner montiert ist.

In diesem Artikel setzen wir das bisher Gelernte zusammen und bauen einen vollständigen Anwendungsfall. Wir bearbeiten einen typischen Transportauftrag aus SAP, und zwar nur mit Peakboard und ProGlove.

## Der Prozess im Überblick

In SAP ist ein Transportauftrag ein Standardobjekt, das angibt, dass Ware aus dem Lager entnommen und an einen anderen Ort gebracht werden muss. Transportaufträge können den Bedarf der Produktion decken oder einen Kundenauftrag erfüllen. In SAP werden Transportaufträge üblicherweise mit den Transaktionen LT01, LT02 usw. bearbeitet.

So läuft die Bearbeitung eines Transportauftrags mit ProGlove und Peakboard ab:

1. Der Werker scannt einen QR-Code, um den Start eines neuen Transportauftrags anzuzeigen.
2. Das System sucht in SAP den nächsten noch unbearbeiteten Transportauftrag.
3. Der Bildschirm zeigt die Positionen des Transportauftrags, und das Scanner-Display zeigt den Lagerplatz der ersten Position.
4. Der Werker sucht den Lagerplatz auf und scannt dessen Code. Der Scan stellt sicher, dass der Werker die Ware nicht aus dem falschen Lagerplatz entnimmt.
5. Das ProGlove-Display gibt die zu entnehmende Menge an.
6. Der Werker entnimmt genau diese Menge aus dem Lagerplatz.
7. Der Werker bestätigt die Entnahme mit einem Doppelklick auf die ProGlove-Taste.
8. Die nächste Position wird aktiviert, und das ProGlove-Display zeigt den nächsten Lagerplatz.
9. Die Schritte 3-6 wiederholen sich, bis der Werker alle Positionen entnommen hat.

Der Gesamtfortschritt wird auf dem Peakboard-Bildschirm angezeigt. Falls also etwas schiefgeht oder der Werker den Überblick verliert, kann er jederzeit zum Bildschirm zurückgehen und die aktuelle Situation prüfen. Der Werker muss den Bildschirm aber nicht ständig im Blick haben, denn alle nötigen Informationen erscheinen auf dem ProGlove-Display.

Der folgende Screenshot zeigt einen Auftrag, dessen erste zwei Positionen bereits entnommen wurden. Die dritte Position wird gerade bearbeitet. Die übrigen Positionen sind noch offen.

![Peakboard-Bildschirm Transfer Order Management mit zwei erledigten Positionen, aktivem Lagerplatz 03-03-05 und QR-Code](/assets/2024-10-25/010.png)

## Die Datenquellen

Sehen wir uns die nötigen Datenverbindungen an. Der folgende Screenshot zeigt eine einfache SAP-Verbindung. Um die Positionen eines Transportauftrags zu erhalten, fragen wir die Tabelle LTAP ab. In einem echten Szenario kann es sinnvoll sein, die Logik zur Ermittlung des nächsten aktiven Transportauftrags in einen RFC-Funktionsbaustein zu verlagern.

![Peakboard-SAP-Datenquelle MyTransferOrderLines mit XQL-Abfrage auf Tabelle LTAP und Vorschau von acht Auftragspositionen](/assets/2024-10-25/020.png)

Für die Anbindung von ProGlove verwenden wir eine Standard-MQTT-Verbindung mit einigen Datenpfaden. So können wir die nützlichen Informationen aus dem JSON-String extrahieren, den ProGlove sendet. Wir brauchen folgende Informationen:
* Den gescannten Code.
* Die Seriennummer (um Informationen an das Display desselben Scanners zurückzuschicken).
* Die Information, ob der Benutzer einen Doppelklick ausgeführt hat.

![Peakboard-MQTT-Datenquelle ProGlove_MQTT mit Datenpfaden für scan_code, device_serial, gateway_serial und doubleclick](/assets/2024-10-25/030.png)

Als Letztes brauchen wir eine tabellenartige Variable, in der wir die Auftragspositionen speichern. Wir benötigen eine eigene Liste, getrennt von den Originaldaten der SAP-Datenquelle, weil wir eine Spalte `Status` hinzufügen müssen. Diese Spalte gibt den Status einer Position an:
* "O" - Noch offen
* "A" - Aktiv
* "D" - Erledigt (Done)

![Peakboard-Listenvariable ActiveOrder mit den String-Spalten State, MaterialNo, MaterialText, Bin und Quantity](/assets/2024-10-25/040.png)

## Die Oberfläche

Die Oberfläche ist ziemlich einfach. Wir verwenden einen QR-Code mit dem festen Wert `$Order_Start$` und eine Styled List. Wie sich Farbe und Icon je nach Status der Position ändern, ist in [der PBMX-Datei](/assets/2024-10-25/SAPProGloveTransferOrder.pbmx) zu sehen.

![Peakboard Designer mit Bildschirm Transfer Order Management, QR-Code und einer an ActiveOrder gebundenen Styled List](/assets/2024-10-25/050.png)

## Die Anwendungslogik

Die Anwendungslogik (die Magie hinter allem) steckt im Refreshed-Event der MQTT-Datenquelle. Dieser Ablauf wird jedes Mal ausgelöst, wenn der Werker etwas mit dem ProGlove-Scanner macht. Es gibt drei Fälle:

* Der Barcode "Order Started" wird gescannt.
* Der Lagerplatz wird gescannt.
* Die Taste am Scanner wird doppelt geklickt.

Es ergibt keinen Sinn, jeden einzelnen Befehl im Detail durchzugehen, aber im Folgenden sehen wir uns die drei Fälle auf hoher Ebene an.

### Hilfsfunktionen

Wir verwenden drei verschiedene Funktionen, um die MQTT-Nachricht an das Display und die Lichter des Scanners zu senden. Sie kapseln das JSON und machen die Hauptfunktion leichter verständlich. Wie das JSON funktioniert, wird in [Teil zwei](/de/hardware/proglove/scanner-feedback/) dieser Artikelserie erklärt.

![Peakboard-Funktion PG1 sendet das ProGlove-Display-JSON per MQTT mit Platzhaltern für Gateway, Scanner, Header und Body](/assets/2024-10-25/055.png)

#### Der Auftrag wird gestartet

Empfangen wir einen Scan des Strings `$order_started$`, möchte der Benutzer einen neuen Auftrag starten. Dann gehen wir so vor:
1. Wir teilen dem ProGlove-Display mit, dass der Auftrag gestartet wurde.
2. Wir fragen die Daten aus SAP ab und füllen unsere Listenvariable mit den Positionen (einfach in einer Schleife über die Originalquelle).
3. Wir senden eine positive Rückmeldung (grünes Licht).
4. Wir setzen die erste Spalte auf "A" für aktiv.
5. Wir senden die Lagerplatzinformation an das Display.

![Peakboard-Bausteine für den Scan Order Started laden SAP-Positionen in ActiveOrder und zeigen den ersten Lagerplatz an](/assets/2024-10-25/060.png)

#### Der Lagerplatz wird gescannt

Wird der Lagerplatz gescannt, prüfen wir, ob es der richtige ist, indem wir ihn mit dem Lagerplatz der aktiven Position vergleichen. Dieser Schritt ist nötig, um sicherzustellen, dass der Werker aus dem richtigen Lagerplatz entnimmt. Stimmt alles, senden wir dem Werker die zu entnehmende Menge. Andernfalls senden wir eine Fehlermeldung.

![Peakboard-Bausteine vergleichen den gescannten Lagerplatz mit der aktiven Position und senden Menge oder negatives Feedback](/assets/2024-10-25/070.png)

#### Die Entnahme bestätigen

Hat der Werker die Ware entnommen, bestätigt er das mit einem Doppelklick auf die ProGlove-Taste. Die aktuelle Position wird auf "D" für "Done" (erledigt) gesetzt, und wir senden dem Werker den nächsten Lagerplatz auf der Liste.

![Peakboard-Bausteine für einen ProGlove-Doppelklick setzen die Position auf D, aktivieren den nächsten Lagerplatz und Feedback](/assets/2024-10-25/080.png)

## Ergebnis und Fazit

In diesem Artikel haben wir gesehen, wie einfach sich eine Peakboard-Anwendung bauen lässt, die einen ProGlove-Scanner mit allen Informationen zu einem SAP-Transportauftrag versorgt. Wir haben den kompletten Kommissionierprozess aufgebaut. Alle weiteren Details der Peakboard-Anwendung sind für das Verständnis von Logik und Architektur nicht nötig.

Am beeindruckendsten ist, wie sich die Stärken von Peakboard und ProGlove zu einem perfekten und sicheren Prozess verbinden lassen.

Hier ist ein Video, das die Anwendung und ihren Aufbau zeigt:

{% include youtube.html id="0NR78z-Igq0" %}
