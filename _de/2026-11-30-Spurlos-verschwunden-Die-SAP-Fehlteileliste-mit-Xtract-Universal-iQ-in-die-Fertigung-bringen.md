---
title: "SAP-Fehlteilliste in der Fertigung mit Peakboard"
description: "Für die SAP-Fehlteilliste aus CO24 gibt es keinen BAPI. Wir führen den Report über Xtract Universal.iQ aus und zeigen die Fehlteile in Peakboard."
date: 2026-11-30 00:00:00 +0000
en_url: /sap/missing-parts-list/
tags: sap usecase
image: /assets/2026-11-30/title.jpg
image_header: /assets/2026-11-30/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
  - name: Das SAP-System fit für die Ausführung von Reports machen
    url: /de/sap/reports-ausfuehren/
  - name: Die Schleusentore öffnen sich - Peakboard Hub lernt, MCP zu sprechen
    url: /de/peakboard-hub/hub-api/mcp/
downloads:
  - name: SAPMissingParts.pbmx
    url: /assets/2026-11-30/SAPMissingParts.pbmx
redirect_from:
  - /de/Spurlos-verschwunden-Die-SAP-Fehlteileliste-mit-Xtract-Universal-iQ-in-die-Fertigung-bringen.html
permalink: /de/sap/fehlteilliste/
---

Die SAP-Fehlteilliste, Transaktion `CO24`, zeigt jede Komponente eines freigegebenen Fertigungsauftrags, die nicht vollständig verfügbar ist, und kein freigegebener BAPI liefert sie. In diesem Artikel führen wir den Report dahinter mit dem Report-Service von Xtract Universal.iQ aus und zeigen die Fehlteile über eine JSON-Datenquelle auf einem Peakboard-Board an.

Peakboard bringt hervorragende SAP-Fähigkeiten mit. Die eingebaute SAP-Datenquelle ruft RFC-Funktionsbausteine und BAPIs auf, liest Tabellen, führt Queries aus und startet sogar ABAP-Reports, und all das haben wir in diesem Blog schon oft genutzt. Warum sollten wir also ein weiteres Produkt zwischen Peakboard und SAP schalten?

Es gibt zwei gute Gründe, genau das mit [Xtract Universal.iQ](https://theobald-software.com) (kurz XIQ) zu tun:

* **Der Kunde setzt XIQ bereits produktiv ein.** Viele Unternehmen nutzen Xtract-Produkte, um ihre Datenplattformen mit SAP-Daten zu versorgen, und die Services sind vom SAP-Team bereits gebaut, getestet und abgenommen. Dann ist es sehr sinnvoll, dieselben Services auch aus Peakboard heraus zu konsumieren, statt einen zweiten, parallelen Weg ins SAP zu öffnen. Ein Weg ins SAP, ein Ort für die Berechtigungen, ein Team, das dafür verantwortlich ist.
* **Die Aufgabe ist etwas, das Peakboard allein nicht so einfach erledigen kann.** XIQ bringt Service-Typen mit, die im Hintergrund viel Schwerarbeit leisten. In diesem Artikel sehen wir uns einen davon an: den **Report**-Service, der einen klassischen ABAP-Listenreport in SAP ausführt und die gedruckte Liste in sauberes JSON verwandelt.

Unser Beispiel ist eine Liste, die jeder Fertigungsplaner kennt und die in der Fertigung nie jemand zu sehen bekommt: die **Fehlteileliste**. Wir sehen sie uns zuerst in SAP an, bauen dann einen XIQ-Service darum herum und bringen sie schließlich auf ein Peakboard-Board, das die Fehlmengen genau dort zeigt, wo die Teile gebraucht werden.

## Der Anwendungsfall: Fehlteile in SAP

Wenn ein Fertigungsauftrag freigegeben wird, prüft SAP, ob alle Komponenten verfügbar sind. Jede Komponente, die nicht vollständig bestätigt werden kann, taucht als Fehlteil auf. Der Planer findet diese Fehlmengen in der Transaktion `CO24`, dem *Fehlteile-Infosystem*. Hinter der Transaktion steckt der ABAP-Report `PPCMP000`.

Das Selektionsbild bietet zwei Blöcke: einen für die Selektion über die Reservierungen und einen für die Selektion über die Aufträge. Für unser Board halten wir es einfach und schränken nur das Werk auf `1000` ein.
![SAP-Selektionsbild CO24 MissingPartsInfoSyst mit Werk 1000, die Quelle für das Peakboard-Board mit der Fehlteileliste](/assets/2026-11-30/sap-co24-selection.png)

Das Ergebnis ist eine Liste mit einer Zeile pro fehlender Komponente. In unserem Beispielsystem sind es vier, drei davon gehören zum Fertigungsauftrag `60004066`. Die erste Zeile erzählt schon die ganze Geschichte: Der Auftrag braucht 4.000 Sechskantschrauben, aber nur 1.207 konnten bestätigt werden. Die anderen Komponenten lassen sich überhaupt nicht bestätigen.
![SAP CO24 Missing Parts Info System für Werk 1000 mit vier Fehlmengen, die später auf einem Peakboard-Bildschirm erscheinen](/assets/2026-11-30/sap-co24-missing-parts.png)

Überlegen wir nun, wie wir das in Peakboard bekommen. Es gibt keinen freigegebenen BAPI, der diese Liste zurückliefert. Wir könnten die Logik nachbauen, indem wir Reservierungen, Bestände und Auftragstabellen lesen und die Bestätigungen selbst berechnen, aber dann würden wir die Verfügbarkeitsprüfung neu implementieren, und diesen Weg will niemand gehen. Die weitaus bessere Quelle ist der Report selbst: Er enthält bereits genau die Logik, der die Planer vertrauen. Die einzige Herausforderung ist, dass ein Report keine Tabelle zurückgibt, sondern eine gedruckte Liste. Und genau hier kommt XIQ ins Spiel.

## Den Service in Xtract Universal.iQ bauen

In XIQ wird jedes Stück SAP-Daten als **Service** veröffentlicht. Ein Service hat eine Quelle (die SAP-Verbindung), einen Typ und ein Ziel. Für unseren Anwendungsfall legen wir einen neuen Service namens `MissingParts` mit dem Typ **Report** und dem Ziel **http-json** an, sodass das Ergebnis als JSON über HTTP verfügbar ist. Mit dem Button **Select Report** suchen wir nach `PPCMP000` und wählen ihn aus.
![Xtract Universal.iQ Designer mit Report-Service MissingParts, Ziel http-json und ABAP-Report PPCMP000 für Peakboard](/assets/2026-11-30/xiq-missingparts-report.jpg)

Wie die Report-Unterstützung von Peakboard selbst stützt sich auch der Report-Service auf einen kleinen Hilfs-Funktionsbaustein in SAP, der den Report in einem Hintergrundjob ausführt und den Spool abholt. Falls er noch nicht installiert ist, beschreibt [dieser Artikel](/de/sap/reports-ausfuehren/), wie das geht.

Jetzt wird es spannend. Ein Listenreport ist nur Text, also muss XIQ wissen, wo eine Spalte endet und die nächste beginnt. Der Button **Detect Columns** führt den Report einmal aus und leitet die Spalten aus dem Listenkopf ab, samt Namen und Längen. Zusätzlich sagen wir XIQ, dass es die ersten drei Zeilen (die Trennlinie, den Spaltenkopf und die Zeile darunter) und die letzte Zeile (die abschließende Trennlinie) überspringen soll. Übrig bleiben die reinen Datenzeilen.
![Xtract Universal.iQ Report-Service für Peakboard mit 3 übersprungenen Zeilen oben, 1 unten und erkannten Ausgabespalten](/assets/2026-11-30/xiq-missingparts-rows-columns.jpg)

Aus dem Selektionsbild des Reports wird der Abschnitt **Selection Parameters**. Dort ist jede Select-Option von `PPCMP000` aufgeführt, und wir füllen `S_WERKS` mit dem Werk `1000`. Eine kleine Falle: Der Report besteht auf Werten in beiden Feldern, also setzen wir **from** und **to** auf `1000`.
![Selection Parameters des Report-Service in Xtract Universal.iQ mit S_WERKS auf Werk 1000 für das Peakboard-Board](/assets/2026-11-30/xiq-missingparts-selection.jpg)

Das war's. Ein Klick auf **Run** führt den Report in SAP aus und zeigt die Ausgabe. Jede Zeile der Liste ist jetzt ein JSON-Objekt, und jede Spalte der Liste ist jetzt eine Property mit der Spaltenüberschrift als Namen.
![Service Output von MissingParts in Xtract Universal.iQ als JSON-Array mit Material, Auftrag und Mengen für Peakboard](/assets/2026-11-30/xiq-missingparts-run-output.jpg)

Zwei Details der Ausgabe sollten wir uns für später merken. Erstens tragen die Werte noch die Auffüllung der Liste, etwa `"   4.000 "`. Zweitens sind die Mengen so formatiert, wie SAP sie für einen deutschen Benutzer druckt: Der Punkt ist das Tausendertrennzeichen, `4.000` bedeutet also viertausend, nicht vier.

Nach dem Speichern kann jeder HTTP-Client den Service aufrufen. Unser XIQ-Server läuft auf einem Rechner namens `comicbookguy`:

```
GET http://comicbookguy:8080/api/v1/services/MissingParts/run
```

Übrigens veröffentlicht die Checkbox **Enable MCP Access** in den Service-Details denselben Service auch als Tool für KI-Agenten. Mehr zu MCP in der Peakboard-Welt steht in unserem [MCP-Artikel](/de/peakboard-hub/hub-api/mcp/).

## Das Peakboard-Board bauen

Das Board steht oben in diesem Artikel zum Download bereit. Um es auszuprobieren, ersetzen wir `comicbookguy` durch den Namen unseres eigenen XIQ-Servers. Dabei ist zu beachten, dass auch eine Peakboard Box XIQ über das Netzwerk erreichen können muss.

### Die Datenquelle

Auf der Peakboard-Seite brauchen wir überhaupt nichts SAP-Spezifisches. Der XIQ-Service ist einfach ein REST-Endpunkt, der JSON liefert, also verwenden wir eine ganz normale **JSON-Datenquelle**. Die Basis-URL zeigt auf den XIQ-Server, und der URL-Pfad ist der `run`-Endpunkt unseres Service. Wir lassen sie alle 300 Sekunden neu laden, was für eine Fehlteileliste mehr als genug ist. Die Vorschau zeigt dieselben vier Zeilen, die wir in `CO24` gesehen haben.
![Peakboard-JSON-Datenquelle MyMissingParts ruft alle 300 Sekunden den XIQ-Endpunkt MissingParts/run auf, mit Vorschau](/assets/2026-11-30/peakboard-json-datasource.png)

Peakboard übernimmt die Property-Namen aus dem JSON als Spaltennamen. Zeichen, die in einem Spaltennamen nicht erlaubt sind, werden ersetzt, aus `Comm. qty` wird also `Comm_ qty`.

### Die Mengen in einem Dataflow umwandeln

Die meisten Rohdaten können so, wie sie sind, auf den Bildschirm. Die Werte tragen zwar noch einige Leerzeichen am Ende, aber Leerzeichen am Ende eines Textes sind in einer Tabelle unsichtbar, also müssen wir sie nicht abschneiden. Bei den Mengen sieht es anders aus: Sie sind Strings im SAP-Listenformat, und wir wollen echte Zahlen, mit denen wir rechnen können. Ein Dataflow namens `MissingPartsList` erledigt das mit nur vier Schritten.
![Peakboard-Dataflow MissingPartsList entfernt Spalten und ergänzt die numerischen Spalten Required, Available und Missing](/assets/2026-11-30/peakboard-dataflow.png)

Der erste Schritt entfernt die Spalten, die wir nicht brauchen, etwa den Lagerort, den Disponenten und die Reservierungsnummer. Dieser Schritt ist wichtiger, als er aussieht. Der Report hat eine Spalte namens `Item`, und `item` ist auch der Name der Variablen, die in einem Dataflow-Skript die aktuelle Zeile repräsentiert. Beides zusammen führt zu einem Konflikt, also entfernen wir die Spalte, bevor irgendein Skript läuft.

Dann fügen wir zwei Spalten vom Datentyp *Number* für die Mengen hinzu. Wir entfernen die Leerzeichen und das Tausendertrennzeichen, machen aus dem Dezimalkomma einen Dezimalpunkt und wandeln das Ergebnis in eine Zahl um:

```lua
-- SAP list output: '4.000' means four thousand, decimals use a comma
local s = item['Reqmt Qty'] or ''
s = s:gsub('[%s%.]', '')
s = s:gsub(',', '.')
return tonumber(s) or 0
```

Zu beachten ist die Klammer-Syntax `item['...']`. Sie ist immer dann nötig, wenn ein Spaltenname Leerzeichen oder Sonderzeichen enthält. Die Spalte `Available` funktioniert genauso mit `Comm_ qty`. Die Spalte `Missing` ist schließlich einfach die Differenz der beiden:

```lua
return item.Required - item.Available
```

Hat der SAP-Benutzer eine andere Dezimaldarstellung, muss die Umwandlung entsprechend angepasst werden. Die Dezimaldarstellung ist eine Einstellung in den Festwerten des Benutzers in SAP (Transaktion `SU3`), und maßgeblich ist hier der Benutzer der XIQ-Verbindung.

### Die KPI-Kacheln versorgen

Die linke Seite des Boards zeigt zwei Kennzahlen: die Zahl der offenen Fehlmengen und die Zahl der betroffenen Fertigungsaufträge. Statt in einem Skript durch die Zeilen zu laufen, lassen wir einen zweiten Dataflow rechnen. `ShortageKPIs` verwendet `MissingPartsList` als Quelle und lädt immer dann neu, wenn seine Quelle aktualisiert wird, sodass die Kacheln stets synchron mit der Tabelle sind.

Kern des Ganzen ist ein einziger **Aggregate**-Schritt mit zwei Funktionen: **Count** liefert uns die Anzahl der Zeilen als `ShortageCount`, und **Distinct count** auf der Spalte `Order` liefert die Anzahl verschiedener Aufträge als `OrderCount`. Ein weiterer *Add column*-Schritt ergänzt die Uhrzeit der letzten Aktualisierung:

```lua
return date.tostring(data.DateTime.getluadate(), 'HH:mm')
```

Wir verwenden hier die Datumsfunktionen von Peakboard statt `os.date()` aus Lua, weil sie mit der lokalen Zeit des Geräts arbeiten.
![Peakboard-Dataflow ShortageKPIs mit Aggregate-Schritt, der ShortageCount 4, OrderCount 2 und die Spalte LastUpdate liefert](/assets/2026-11-30/peakboard-kpi-dataflow.png)

Das Ergebnis ist eine Liste mit genau einer Zeile. Die Textfelder auf dem Bildschirm sind direkt an ihre Werte gebunden, zum Beispiel `{ShortageKPIs[0].ShortageCount}` für die Zahl der offenen Fehlmengen. Keine Variablen und keine Skripte nötig.

### Das Ergebnis

Die rechte Seite des Boards ist eine Styled Table, die an den Dataflow `MissingPartsList` gebunden ist und Bedarfsdatum, Auftrag, Material, Bezeichnung und die drei Mengen zeigt. Hier ist das fertige Board mit den vier Fehlmengen aus unserem Beispielsystem:
![Peakboard Shortage Monitor mit 4 offenen Fehlmengen, 2 betroffenen Aufträgen und Fehlteiletabelle für Werk 1000 aus CO24](/assets/2026-11-30/peakboard-missingparts-result.png)

## Zusammenfassung

Die Fehlteileliste ist einer dieser SAP-Reports, die genau die richtigen Informationen enthalten, aber am falschen Ort leben: auf dem Bildschirm des Planers statt neben der Montagelinie. Mit dem Report-Service von Xtract Universal.iQ haben wir den Report in einen JSON-Endpunkt verwandelt, ohne eine einzige Zeile ABAP zu schreiben, und Peakboard musste nur das tun, was es am besten kann: abholen, berechnen und visualisieren.

Dasselbe Muster funktioniert für viele andere klassische Listenreports, die kein BAPI-Gegenstück haben. Und wenn das Unternehmen XIQ ohnehin für seine Datenplattform nutzt, wird das Board einfach zu einem weiteren Konsumenten eines Service, den es bereits gibt.
