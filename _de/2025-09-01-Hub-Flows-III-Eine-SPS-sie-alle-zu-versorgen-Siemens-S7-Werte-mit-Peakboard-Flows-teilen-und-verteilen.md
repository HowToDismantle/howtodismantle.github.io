---
title: "Siemens-S7-Werte mit Hub Flows verteilen (Hub Flows III)"
description: "Viele Dashboards brauchen dieselben Siemens-S7-Werte. Ein Hub Flow liest die SPS einmal und schreibt die Werte in Hub-Variablen, die jede Anwendung nutzt."
date: 2025-09-01 00:00:00 +0000
en_url: /peakboard-hub/hub-flows/siemens-s7-values/
tags: hubflows
image: /assets/2025-09-01/title.png
image_header: /assets/2025-09-01/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Hub Flows
    url: /de/peakboard-hub/hub-flows/
downloads:
  - name: SiemensS7Distribution.pbfx
    url: /assets/2025-09-01/SiemensS7Distribution.pbfx
  - name: SiemensS7Consumer.pbmx
    url: /assets/2025-09-01/SiemensS7Consumer.pbmx
redirect_from:
  - /de/Hub-Flows-III-Eine-SPS-sie-alle-zu-versorgen-Siemens-S7-Werte-mit-Peakboard-Flows-teilen-und-verteilen.html
permalink: /de/peakboard-hub/hub-flows/siemens-s7-werte/
---
Wenn viele Peakboard-Anwendungen dieselben Werte aus einer Siemens-S7-SPS brauchen, kann ein Hub Flow die SPS einmal lesen und die Werte in Hub-Variablen schreiben, sodass die SPS nur einen Client hat und jedes Dashboard dieselben Daten bekommt. Im dritten Teil unserer Reihe zu [Hub Flows](/de/peakboard-hub/hub-flows/) legen wir die Hub-Variablen an, bauen den Flow, stellen ihn bereit und nutzen die Werte in den Anwendungen.

Mit Hub Flows lassen sich automatisierte Aufgaben im Hintergrund ausführen, ganz ohne Benutzerinteraktion. Die Grundlagen der Hub Flows haben wir in [Teil I](/de/peakboard-hub/hub-flows/mqtt-nachrichten-historisieren/) und [Teil II](/de/peakboard-hub/hub-flows/sap-kapazitaetsdaten/) unserer Hub-Flows-Serie behandelt. In diesem Artikel sehen wir uns einen weiteren typischen Anwendungsfall für Hub Flows an.

## Das Szenario

Angenommen, in einer Fabrik steht eine Siemens-S7-SPS. Die S7 "weiß", was eine Maschine gerade tut. Sie weiß, ob die Maschine rund läuft, und wenn es ein Problem gibt, kennt sie die Ursache.

Nehmen wir weiter an, dass eine große Zahl von Peakboard-Anwendungen die Informationen aus der S7 braucht. Zum Beispiel stehen an verschiedenen Stellen in der Fabrik Peakboard Boxen mit unterschiedlichen Dashboards, die alle dieselben Informationen aus der S7 verwenden.

Es ist keine gute Idee, all diese Peakboard-Apps einzeln mit der S7 zu verbinden, denn das kann die S7 überlasten. Siemens-SPSen unterstützen keine große Zahl eingehender Verbindungen.

## Die saubere Lösung

Stattdessen legen wir einen Hub Flow an. Das funktioniert so:
1. Der Hub Flow verbindet sich mit der S7 und liest die benötigten Daten aus. Keine der Peakboard-Apps verbindet sich mit der S7, die S7 muss also nur eine einzige Verbindung bedienen.
1. Der Hub Flow verarbeitet die Rohdaten, um die Werte zu erhalten, die er braucht.
1. Der Hub Flow speichert jeden Wert in einer eigenen Hub-Variable. Ein vorheriger Wert in der Hub-Variable wird dabei überschrieben.
    * Es könnte zum Beispiel eine boolesche Hub-Variable geben, die angibt, ob die S7 ein Problem erkennt oder nicht.

Der Hub Flow läuft automatisch alle 10 Sekunden. Bei jeder Ausführung wiederholt er die Schritte 1 bis 3.

### Die Peakboard-App

Außerdem müssen die Peakboard-Anwendungen mit den Hub-Variablen verbunden werden. Das sieht so aus:
1. Braucht eine Peakboard-Anwendung die Daten der S7, abonniert sie die Hub-Variablen, die der Flow veröffentlicht. Eine Anwendung abonniert nur die Variablen, die sie braucht.
    * Muss eine App zum Beispiel wissen, ob die S7 ein Problem erkennt, abonniert sie die Hub-Variable `problem_detected`. Andere Variablen, etwa eine Variable `energy_consumption`, muss sie nicht abonnieren - diese Daten braucht sie schlicht nicht.
1. Der Flow schreibt einen neuen Wert in eine Hub-Variable.
1. Der Peakboard Hub benachrichtigt alle Peakboard-Apps, die diese Hub-Variable abonniert haben.
1. Wird eine Anwendung benachrichtigt, verarbeitet sie die neuen Daten und aktualisiert ihr Dashboard entsprechend.
    * Sieht eine App zum Beispiel, dass `problem_detected` jetzt `TRUE` ist, könnte sie eine Statusanzeige von Grün auf Rot schalten. Oder sie verschickt eine automatische E-Mail an einen Vorgesetzten.

Diese Architektur basiert auf dem [Publish-Subscribe-Muster](https://en.wikipedia.org/wiki/Publish%E2%80%93subscribe_pattern).

Jetzt bauen wir ein Beispiel auf Basis dessen, was wir gerade besprochen haben.

## Die Hub-Variablen vorbereiten

Zuerst legen wir im Hub-Portal drei Hub-Variablen an.

| Hub-Variable | Datentyp | Beschreibung |
| -------- | --------- | ----------- |
| `IsRunning` | Boolean | Ob die angeschlossene Maschine läuft.
| `RunningSpeed` | Number | Die Geschwindigkeit, mit der die Maschine läuft, sofern sie läuft. Andernfalls 0.
| `ErrorMessage` | String | Die Fehlermeldung, falls bei der Maschine ein Problem auftritt. Andernfalls ein leerer String.

![Dialog Add MQTT Variable im Peakboard Hub mit dem Identifier RunningSpeed, Datentyp number und Option Add constraints](/assets/2025-09-01/010.png)

So sehen unsere drei Variablen nach dem Anlegen aus:

![Variables-Seite im Peakboard Hub mit den Shared Variables IsRunning, ErrorMessage mit Running und RunningSpeed mit 58](/assets/2025-09-01/020.png)

## Den Flow anlegen

Im Peakboard Designer legen wir ein neues Flow-Projekt an.

Wir legen drei lokale Variablen an, die zu den Hub-Variablen passen, mit denselben Namen und Datentypen.

Außerdem verbinden wir jede Variable mit der zugehörigen Hub-Variable:
1. Die Variable bearbeiten.
1. Zum Tab *Peakboard Hub* wechseln.
1. Unter *Peakboard Hub Variables* die passende Hub-Variable auswählen.

Sobald sich unsere lokalen Variablen ändern, aktualisiert der Flow automatisch die Hub-Variablen.

![Peakboard-Dialog Edit variable für die lokale Variable ErrorMessage, verbunden mit der Peakboard-Hub-Variable ErrorMessage](/assets/2025-09-01/030.png)

### Die Datenquelle vorbereiten

Als Nächstes legen wir eine Datenquelle für die S7-Daten an. Wir verwenden die Standard-Datenquelle für Siemens S7.

Wir konfigurieren sie so, dass sie auf die drei Variablen in der S7 zugreift:

![Peakboard-Dialog Add Siemens S7 Data für MySiemensS7 mit den Variablen IsRunning, ErrorMessage und RunningSpeed](/assets/2025-09-01/040.png)

### Die Variablen schreiben

Danach legen wir eine einfache Funktion an, die die Werte aus der S7-Datenquelle nimmt und in die lokalen Variablen schreibt (zur Erinnerung: Jede Änderung an den lokalen Variablen wird automatisch an die Hub-Variablen übertragen).

![Peakboard-Funktion WriteVariable mit Blöcken, die IsRunning, ErrorMessage und RunningSpeed aus Zeile 0 von MySiemensS7 setzen](/assets/2025-09-01/050.png)

## Den Hub Flow bauen und deployen

Der Flow läuft automatisch alle 10 Sekunden. Alle 10 Sekunden macht er Folgendes:
1. Die Siemens-S7-Datenquelle neu laden, um neue Daten aus der S7 zu holen.
1. Die Funktion ausführen, die die S7-Rohdaten verarbeitet und die lokalen Variablen aktualisiert. (Dadurch werden automatisch die Hub-Variablen aktualisiert.)

![Peakboard-Hub-Flow ProcessS7 mit periodischem Trigger alle 10 Sekunden, Reload von MySiemensS7 und Run function WriteVariable](/assets/2025-09-01/060.png)

Wir deployen den Hub Flow, und er legt sofort los:

![Flows-Seite im Peakboard Hub für ProcessS7 mit grünen Schritten Periodic 10 sec, LoadList und RunFunction WriteVariable](/assets/2025-09-01/070.png)

Wie zu sehen ist, aktualisiert der Flow die Hub-Variablen mit den Daten aus der S7:

![Vom Flow aktualisierte Shared Variables im Peakboard Hub mit IsRunning aktiv, ErrorMessage Part Stuck und RunningSpeed 0](/assets/2025-09-01/080.png)

## Die Daten nutzen

Jetzt legen wir eine Peakboard-App an, die die Daten aus diesem Hub Flow verwendet.

Wir legen drei Variablen an und binden sie an die drei Hub-Variablen. Diese Variablen funktionieren wie normale Variablen, nur dass sie sich automatisch aktualisieren, sobald sich die zugehörigen Hub-Variablen ändern.

Danach fügen wir ein paar Controls hinzu, um die drei Variablen zu visualisieren:
* Ein Icon-Control für `IsRunning`, umgesetzt mit bedingter Formatierung.
* Ein Gauge-Control für `RunningSpeed`.
* Ein Text-Control für `ErrorMessage`. Gibt es keinen Fehler, zeigt es standardmäßig *Running* an.

![Peakboard Designer mit Hub-Variablen für ein Icon mit bedingter Formatierung, ein RunningSpeed-Gauge und einen Statustext](/assets/2025-09-01/090.png)

Das Video zeigt, wie unsere App aussieht, wenn die S7 einen Fehler erkennt:

![Animierte Peakboard-App mit Häkchen-Icon, RunningSpeed-Gauge und Statustext Running, die auf einen S7-Fehler reagieren](/assets/2025-09-01/result.gif)

## Fazit

Wir haben gezeigt, wie sich eine SPS von den Peakboard-Apps entkoppeln lässt, die ihre Daten brauchen. Mit Hub Flows und Hub-Variablen entsteht eine hoch skalierbare Architektur - selbst dann, wenn die direkte Anbindung an die SPS stark eingeschränkt ist, wie bei der S7.

Anders als in unserem vorherigen Beispiel mit dem [SAP-Caching](/de/peakboard-hub/hub-flows/sap-kapazitaetsdaten/) findet die Datenübertragung (der Variablen) hier in Echtzeit statt. Die Peakboard-Apps müssen die Daten also nicht regelmäßig abfragen.
