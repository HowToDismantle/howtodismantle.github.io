---
title: "Karten-Control in Peakboard am Beispiel der Chicago L nutzen"
description: "Das Karten-Control von Peakboard zeigt Positionen, Routen und Flächen. Wir bauen eine Live-Karte der Chicagoer Blue Line mit der CTA-API und GeoJSON-Ebenen."
date: 2026-11-16 00:00:00 +0000
en_url: /ui-design/map-control/
tags: maps api ui
image: /assets/2026-11-16/title.jpg
image_header: /assets/2026-11-16/title.jpg
bg_alternative: true
read_more_links:
  - name: Artikel rund um Karten
    url: /de/ui-design/karten-control/
  - name: Artikel rund um APIs (Englisch)
    url: /category/api
  - name: Artikel rund um UI
    url: /de/ui-design/
downloads:
  - name: CTABlueLineMap.pbmx
    url: /assets/2026-11-16/CTABlueLineMap.pbmx
  - name: chicago_blue_line.geojson
    url: /assets/2026-11-16/chicago_blue_line.geojson
  - name: blue_line_stations.geojson
    url: /assets/2026-11-16/blue_line_stations.geojson
redirect_from:
  - /de/Schienen-Stationen-und-Kartenkacheln-Die-Chicagoer-L-auf-einer-Peakboard-Karte.html
permalink: /de/ui-design/karten-control/
---
Das Karten-Control von Peakboard zeigt, wo sich etwas befindet, etwa Fahrzeuge, Techniker oder Sendungen, als Markierungen, Routen und Flächen auf einer Karte. In diesem Artikel stellen wir seine Funktionen vor und bauen eine Live-Karte der Chicagoer Blue Line: Zugpositionen aus der CTA-API, aufbereitet in einem Dataflow, dazu zwei GeoJSON-Ebenen für Strecke und Stationen. Weitere Controls liegen in unserem Ordner [UI-Design](/de/ui-design/).

Das meiste, was wir auf ein Dashboard bringen, beantwortet die Frage *wie viel* oder *wie lange*. Eine Karte beantwortet eine andere Frage, und zwar eine, bei der Tabellen furchtbar schlecht sind: *wo*. Wo ist der Stapler, wo ist der Lkw, wo ist der Techniker, wo ist die Sendung gerade. Sobald die Antwort eine Position statt einer Zahl ist, ist eine Liste von Koordinaten in einer Tabelle nahezu nutzlos, während ein Punkt auf einer Karte in einer halben Sekunde verstanden wird.

Peakboard hat genau dafür ein Karten-Control, und es kann deutlich mehr, als Pins auf eine Weltkarte zu setzen. In diesem Artikel machen wir einen Rundgang durch seine Möglichkeiten und bauen dann etwas, das das meiste davon auf einmal zeigt: eine Live-Karte der Chicagoer Blue Line, mit der Strecke und allen Stationen darunter und den echten Zügen, die sich darüber bewegen, gespeist aus der öffentlichen API der Chicago Transit Authority.

## Was das Karten-Control kann

Das Control besteht aus drei Ebenen, die unabhängig voneinander konfiguriert werden, und der Trick für einen guten Einsatz besteht darin, sie im Kopf auseinanderzuhalten.

**Die Basiskarte** ist das Bild darunter. Ab Werk bietet sie OpenStreetMap Standard, den Humanitarian-Stil, OpenTopoMap und CyclOSM an; alle laden ihre Kacheln aus dem Internet. Eine eigene Kachelserver-URL in der Form `https://tiles.example.com/{z}/{x}/{y}.png` wird ebenfalls akzeptiert, und für ein Board, das stark genutzt wird, ist das die höfliche Variante, denn die Nutzungsrichtlinie für OpenStreetMap-Kacheln deckt hohen Traffic nicht ab. Die letzte Option ist die interessante: **None**. Ohne Basiskarte wird überhaupt nichts aus dem Internet geladen, und die Karte zeichnet nur ihre eigenen Ebenen. Genau das macht einen Offline-Hallenplan in einer Fertigung ohne Internetzugang möglich, und es ist dasselbe Control, kein anderes.

**Die Pins** kommen aus einer Datenquelle. Wir geben eine Spalte für den Breitengrad und eine für den Längengrad an, in Dezimalgrad, und optional eine für die Beschriftung und eine für die Farbe. Jede Zeile wird zu einem Pin, Zeilen mit ungültigen Koordinaten werden übersprungen, und das ist schon der ganze Vertrag. Es gibt keinen Pin-Designer und keinen Dialog pro Pin; was die Datenquelle liefert, steht auf der Karte. Ein angetippter Pin löst das Event `PinTapped` mit dem Zeilenindex des Pins aus, sodass ein Tippen die Zeile nachschlagen und neben der Karte eine Detailkarte anzeigen kann.

**Die GeoJSON-Ebenen** werden über der Basiskarte und unter den Pins gezeichnet. GeoJSON ist die Lingua franca für Geometrie: Punkte, Linien und Flächen in einer schlichten JSON-Datei. Das heißt, jedes GIS-Werkzeug der Welt exportiert es, jedes Open-Data-Portal bietet es an, und ein von Hand gezeichnetes Hallenlayout lässt sich zur Not im Texteditor schreiben. Ebenen können aus den Ressourcen der Anwendung kommen, und Skripte können zur Laufzeit mit `addgeojsonlayer()` weitere hinzufügen, sie ersetzen, indem sie denselben Namen erneut hinzufügen, oder sie mit `removegeojsonlayer()` und `cleargeojsonlayers()` entfernen.

Zählen wir die Teile zusammen, wird die Bandbreite des Möglichen schnell groß. Der Zoom reicht von 1, dem ganzen Planeten, bis 24, das sind Details innerhalb eines einzelnen Raums, und das Control kann mit Plankoordinaten statt mit geografischen arbeiten. Ein Grundriss mit eigenem Ursprung und eigenem Maßstab in Metern ist also eine vollwertige Karte. Pins in so einem Plan sind FTS, Paletten oder Personen statt Lieferwagen. Als GeoJSON gezeichnete Flächen werden zu Zonen, und das Control löst Events aus, wenn etwas eine Zone betritt oder verlässt. Das ist ein Geofence unter anderem Namen.

Für unseren Rundgang bleiben wir draußen, denn dort gibt es eine Datenquelle, die mehr Spaß macht als alles, was wir uns ausdenken könnten.

## Die CTA-API in Kürze

Die Chicago Transit Authority betreibt das Schnellbahnnetz, das in der Stadt alle nur die L nennen, und sie veröffentlicht eine **Train Tracker API**, die meldet, wo ihre Züge gerade sind. Sie ist kostenlos, braucht einen Key, und der Key kommt nach einer kurzen Registrierung auf der CTA-Entwicklerseite per Mail. Es gibt ein Rate Limit, und die Nutzungsbedingungen bitten darum, vernünftig zu bleiben, was wir auch tun werden.

Der Aufruf, den wir brauchen, ist eine einzige URL:

```
https://lapi.transitchicago.com/api/1.0/ttpositions.aspx?key=<our key>&rt=blue&outputType=JSON
```

Drei Parameter erledigen die Arbeit. `key` ist der API-Key, `rt` benennt die Linie nach ihrer Farbe (`red`, `blue`, `brn`, `g`, `org`, `p`, `pink`, `y`), und `outputType=JSON` fordert JSON an statt des XML, das die API sonst liefert. Mehrere Linien lassen sich auf einmal angeben, durch Kommas getrennt.

Zurück kommt ein kleiner Umschlag um eine Liste von Zügen:

```json
{"ctatt":{"tmst":"2026-11-13T04:03:58","errCd":"0","errNm":null,
  "route":[{"@name":"blue","train":[
    {"rn":"101","destSt":"30077","destNm":"Forest Park","trDr":"5",
     "nextStaId":"40590","nextStpId":"30116","nextStaNm":"Damen",
     "prdt":"2026-11-13T04:03:25","arrT":"2026-11-13T04:04:25",
     "isApp":"1","isDly":"0","flags":null,
     "lat":"41.9131","lon":"-87.68265","heading":"123"}
  ]}]}}
```

Die Felder, die für ein Dashboard wichtig sind, sind überschaubar. `rn` ist die Run Number, die Identität genau dieses Zuges für den Tag. `destNm` ist das Fahrtziel und `trDr` die Richtung als Code, `1` für das eine Ende der Linie und `5` für das andere. `nextStaNm` und `arrT` sind die nächste Station und die voraussichtliche Ankunft dort, `isApp` sagt, dass der Zug sich ihr nähert, und `isDly`, dass er sich nicht so bewegt, wie er sollte. Und dann die drei, die diesen Artikel zu einem Artikel über Karten machen: `lat`, `lon` und `heading`.

Ein Detail entscheidet darüber, wie der Rest der Anwendung aussieht: Die Liste enthält **eine Zeile pro Zug, der gerade fährt**, und sonst nichts. Für einen abgestellten Zug gibt es keine Zeile, und die Zahl der Zeilen ändert sich von Aufruf zu Aufruf, wenn Züge ihre Fahrt beginnen und beenden. Das passt perfekt zum Karten-Control, denn Pins sind genauso flüchtig wie die Zeilen dahinter.

## Die Datenquelle

Im Designer ist das eine gewöhnliche JSON-Datenquelle auf einer URL-Verbindung, die auf `https://lapi.transitchicago.com` zeigt. Der Pfad mit seinen drei Parametern kommt in die Datenquelle, der JSON-Pfad `ctatt.route[0].train` holt das Zug-Array aus dem Umschlag, und die Spalten kommen direkt aus der Vorschau.

![Peakboard-JSON-Datenquelle lädt alle 10 Sekunden die Zugpositionen der CTA Blue Line mit Zugnummern und Zielen](/assets/2026-11-16/peakboard-map-data-source.png)

Jede Spalte kommt als String an, `lat` und `lon` eingeschlossen, und das ist in Ordnung; das Karten-Control parst sie selbst. Der Reload-Status ist **Periodic** mit zehn Sekunden, was die Pins in Bewegung hält, ohne die API zu überlasten. Schnelleres Abfragen würde nichts bringen, denn die Züge melden ihre Position nicht häufiger.

## Der Dataflow

Die Karte möchte eine Farbspalte und eine Beschriftungsspalte, und die API liefert keine von beiden. Sie zu erzeugen ist eine Aufgabe für einen Dataflow, der auf der JSON-Quelle sitzt, und der ganze Flow besteht aus zwei hinzugefügten Spalten.

Die erste ist **Color**, und hier macht sich der Richtungscode bezahlt:

```lua
-- trDr 1 = towards O'Hare, 5 = towards Forest Park
if item.trDr == '1' then
  return '#FFFF7A00'
end

return '#FFC2185B'
```

![Peakboard-Dialog Add column für die Spalte Color mit Lua-Skript, das je Fahrtrichtung trDr eine eigene Hex-Farbe liefert](/assets/2026-11-16/peakboard-map-color-script.png)

Die zweite ist **Label**, der Text, der neben jedem Pin mitfährt:

```lua
return item.rn .. ' to ' .. item.destNm
```

![Peakboard-Dataflow BlueLine mit Add column Color und Label und Vorschau mit acht Zügen Richtung Forest Park und O'Hare](/assets/2026-11-16/peakboard-map-dataflow.png)

Der Reload-Status des Dataflows ist **Triggered by source**, sodass bei jedem Mal, wenn die JSON-Quelle frische Positionen bringt, die beiden Spalten neu aufgebaut werden und die Karte neu zeichnet. Sonst muss nichts verdrahtet werden.

Es lohnt sich, festzuhalten, was uns das bringt. Zwei Züge am selben Bahnsteig, einer Richtung O'Hare und einer Richtung Forest Park, sind auf dem Bildschirm sichtbar unterschiedliche Objekte, und der Unterschied kostete fünf Zeilen Lua in einem Dataflow statt irgendetwas an der Karte selbst.

## Das Karten-Control

Jetzt kommt das Control auf den Bildschirm und die Datenquelle hinein. `Source` zeigt auf den Dataflow, `Latitude` und `Longitude` auf die Spalten `lat` und `lon`, `Label` und `Color` auf die beiden, die wir gerade gebaut haben.

![Peakboard Designer mit ausgewähltem Karten-Control über Chicago, Datenquelle BlueLine, Spalten lat und lon, Label, Zoom 12](/assets/2026-11-16/peakboard-map-control-properties.png)

Der Rest ist Bildausschnitt. Das Zentrum liegt nahe der Mitte der Linie und der Zoom auf 12, womit die Blue Line von O'Hare im Nordwesten bis Forest Park im Westen auf einen Bildschirm passt. **Fit to pins** bleibt bewusst aus: Es würde die Karte bei jedem Reload neu ausrichten, wenn Züge auftauchen und verschwinden, und eine Karte, die alle zehn Sekunden herumspringt, ist unlesbar. Der Pin-Stil ist **Point**, ein einfacher Punkt statt der klassischen Stecknadel, denn bei diesem Zoom verdeckt eine Stecknadel ein halbes Stadtviertel, und die Pin-Größe ist 36, damit ein Zug deutlich größer ist als eine Station.

## Zwei GeoJSON-Ebenen

Pins auf einer einfachen Straßenkarte würden schon funktionieren, aber das Ergebnis erzählt nur die halbe Geschichte: Die Punkte liegen sichtbar in Chicago, und das war's. Was daraus einen Liniennetzplan macht, ist die Geometrie darunter, und hier kommen die beiden GeoJSON-Ebenen ins Spiel.

Die Stadt Chicago veröffentlicht beide Teile auf ihrem Open-Data-Portal: die Geometrie der Hochbahn- und U-Bahn-Strecken und die Liste aller L-Haltestellen mit ihren Koordinaten. Beides gibt es als GeoJSON, und beides deckt das ganze Netz ab, die einzige echte Arbeit ist also, die Blue Line herauszufiltern.

Die erste Ebene, `chicago_blue_line.geojson`, enthält die 34 Streckenabschnitte der Linie als `MultiLineString`-Features. Die zweite, `blue_line_stations.geojson`, enthält ihre 33 Stationen als Punkte. Die Haltestellendatei führt einen Eintrag pro Bahnsteig, eine Station mit Zügen in beide Richtungen taucht also zweimal auf; erst das Zusammenfassen über die Stations-ID macht aus 66 Bahnsteigzeilen 33 Stationspunkte.

Beide Dateien kommen in die Ressourcen der Anwendung und werden dann als Ebenen zum Karten-Control hinzugefügt, jede mit ihrer eigenen Farbe.

![Peakboard-Dialog Edit GeoJSON layers mit den Ebenen Blue Line und Stations, jeweils mit GeoJSON-Datei und eigener Farbe](/assets/2026-11-16/peakboard-map-geojson-layers.png)

Zwei Dinge über GeoJSON in diesem Control sind es wert, aufgeschrieben zu werden, denn beide haben uns Zeit gekostet.

**Features können ihren eigenen Stil mitbringen.** Die Ebenenfarbe in den Eigenschaften gilt für alles in der Datei, aber jedes Feature, das sein eigenes `stroke`, `stroke-width`, `fill` oder `marker-color` mitbringt, behält es. Das sind die simplestyle-Konventionen, die viele Werkzeuge ohnehin schreiben, und mit ihnen kann eine einzige Datei zum Beispiel eine rote und eine grüne Zone enthalten.

```json
{
  "type": "Feature",
  "properties": { "station": "Damen", "marker-color": "#141E30" },
  "geometry": { "type": "Point", "coordinates": [-87.67584, 41.909212] }
}
```

**Eine Eigenschaft namens `name` wird zu einer dauerhaften Beschriftung.** Das Control sucht bei jedem Feature nach `name`, `title` oder `label` und zeichnet, wenn es fündig wird, daraus eine Beschriftung auf die Karte, die nie wieder verschwindet. Bei 33 Stationen ergab das eine Wand aus weißen Kästchen, die die Strecke auf dem Abschnitt, auf dem die Linie von Ost nach West verläuft, komplett verdeckte, und die Karte sah eher kaputt als belebt aus. Die Eigenschaft in `station` umzubenennen hat das mit einer einzigen Änderung gelöst: Der Name steht weiterhin in der Datei für alles, was ihn lesen will, und die Karte bleibt aufgeräumt.

## Das Ergebnis

Die Anwendung lädt alle zehn Sekunden neu, und die Züge kriechen in beide Richtungen die Linie entlang, orange Richtung O'Hare und magenta Richtung Forest Park, mit Run Number und Fahrtziel daneben.

![Fertige Peakboard-Karte von Chicago mit Blue-Line-Strecke, Stationspunkten und beschrifteten Live-Zügen Richtung O'Hare](/assets/2026-11-16/peakboard-map-result.png)

Es lohnt sich, eine Minute zuzuschauen. Vor dem Loop drängen sich die Züge, die Lücken auf dem Ast nach Forest Park sind sichtbar größer als auf der Seite nach O'Hare, und hin und wieder verschwindet ein Pin, weil die Fahrt zu Ende ist. Nichts davon steht als Zahl in den Daten, und alles davon ist auf der Karte offensichtlich.

## Zusammenfassung

Das Karten-Control hat sich als drei einfache Ideen herausgestellt, die aufeinander aufbauen: eine Basiskarte, Pins aus einer Datenquelle und GeoJSON darüber. Alles Interessante passiert in der Art, wie sie kombiniert werden. Datenquelle und Dataflow in diesem Beispiel sind dieselbe Art von Leitungsbau, die wir auch für eine Tabelle machen würden, und die Geometrie ist eine Datei aus einem Open-Data-Portal, die wir einmal gefiltert und danach nie wieder angefasst haben.

Genau deshalb lässt sich das so direkt auf die Fertigung übertragen. Tauschen wir die CTA-API gegen die Staplerpositionen aus einem Flottensystem, die Blue-Line-Strecke gegen das GeoJSON eines Hallenlayouts und stellen die Basiskarte auf None, wird aus denselben drei Ebenen eine Indoor-Karte eines Werks, die überhaupt keine Internetverbindung braucht. Die Züge waren nur die unterhaltsamste Art, das zu zeigen.

Das komplette Beispiel steht oben in diesem Artikel zum Download bereit, zusammen mit den beiden GeoJSON-Dateien. Der API-Key im Beispiel ist ein Platzhalter, ein eigener Key ist also das Einzige, was wir brauchen, um die Züge fahren zu sehen.
