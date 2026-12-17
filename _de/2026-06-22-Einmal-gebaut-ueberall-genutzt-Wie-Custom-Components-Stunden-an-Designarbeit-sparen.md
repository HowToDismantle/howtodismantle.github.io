---
title: "Eigene Komponenten in Peakboard wiederverwenden"
description: "Custom Components machen in Peakboard aus einem UI-Element einen Master mit vielen Instanzen. Wir bauen eine KPI-Kachel und ein Kopfmenü als Beispiele."
date: 2026-06-22 00:00:00 +0200
en_url: /ui-design/custom-components/
tags: ui
image: /assets/2026-06-22/title.png
image_header: /assets/2026-06-22/title.png
bg_alternative: true
read_more_links:
  - name: Peakboard 4.3 - Optimiert, verfeinert und bereit zum Skalieren
    url: /de/administration/releases/peakboard-4-3/
  - name: Peakboard UI Hacks - Eigene Dialoge auf dem nächsten Level
    url: /de/ui-design/eigene-dialoge/
  - name: Unendliche Präzision - Hochwertige UIs mit parametrisierten Dataflows und verschachtelten Styled Lists
    url: /de/ui-design/verschachtelte-listen/
  - name: Artikel rund um UI
    url: /de/ui-design/
downloads:
  - name: MyReuseableComponents.pbmx
    url: /assets/2026-06-22/MyReuseableComponents.pbmx
  - name: ReuseableMenuComponent.pbmx
    url: /assets/2026-06-22/ReuseableMenuComponent.pbmx
redirect_from:
  - /de/Einmal-gebaut-ueberall-genutzt-Wie-Custom-Components-Stunden-an-Designarbeit-sparen.html
permalink: /de/ui-design/eigene-komponenten/
---
Custom Components, eingeführt mit [Peakboard 4.3](/de/administration/releases/peakboard-4-3/), folgen dem DRY-Prinzip: Ein UI-Element wird einmal als Master gebaut, als Instanz auf vielen Screens platziert und an einer Stelle geändert. In diesem Artikel bauen wir eine KPI-Kachel als Komponente, nutzen sie auf mehreren Screens und ergänzen ein zweites Beispiel, ein Kopfmenü. Unternehmensweite Designregeln behandelt unser Artikel zu [Enterprise-Templates](/de/administration/enterprise-template/).

Jeder Peakboard-Entwickler kennt diese Szene. Wir bauen eine saubere KPI-Kachel, feilen an der Typografie, treffen den Eckenradius genau richtig und kopieren das Ganze dann auf vier weitere Bildschirme. Eine Woche später wünscht sich jemand einen um 2px knapperen Schatten, und wir sitzen um Mitternacht wieder im Designer und suchen alle Kopien einzeln zusammen. Softwareentwickler haben für dieses Antipattern seit dreißig Jahren einen Namen - DRY, "Don't Repeat Yourself" - und die Antwort von Peakboard darauf sind [Custom Components](https://help.peakboard.com/controls/Basics/en-components.html): ein Master, viele Instanzen, eine Stelle zum Bearbeiten. Bauen wir eine.

Für das Beispiel verwenden wir das Daten-Backend aus unserem [LoRaWAN-Artikel](/de/hardware/lorawan-the-things-network/) wieder - einen Sensor Dragino LHT65SE3, der Temperatur- und Feuchtigkeitswerte über The Things Network und MQTT an Peakboard liefert. Das fertige Peakboard-Projekt steht als Download bereit (`MyReuseableComponents.pbmx`), sodass wir es im Designer öffnen und mitbauen oder vorspringen und es auseinandernehmen können.

## Eine eigene Komponente bauen

In unserem Beispiel bauen wir eine kleine Komponente für eine KPI-Kachel. Sie besteht aus fünf Controls: einem Icon, einer Beschriftung, dem eigentlichen Wert, einem Feld für die Einheit und einem Rechteck, das als Hintergrund hinter allem anderen liegt. Sind alle fünf ausgewählt, öffnet ein Rechtsklick das Kontextmenü mit dem Eintrag **Create component**.

![Kontextmenü im Peakboard Designer auf der markierten Kachel External Temp. mit dem Eintrag Create component und Ctrl+Q](/assets/2026-06-22/peakboard-designer-create-component-context-menu.png)

Bis hierhin verhält sie sich wie eine normale Gruppe von Controls. Der Unterschied zeigt sich, nachdem wir der Komponente im folgenden Dialog einen Namen gegeben haben.

![Dialog Create Component im Peakboard Designer mit Component Name ValueTile, Farbe #FF2196F3 und den Buttons OK und Cancel](/assets/2026-06-22/peakboard-designer-create-component-naming-dialog.png)

Ab diesem Moment lebt die Komponente im Control-Bereich auf der linken Seite und kann wie jedes eingebaute Control auf jeden Bildschirm des Projekts gezogen werden.

![Symbolleiste im Peakboard Designer mit neuem Tab Components, der das Icon der Custom Component ValueTile samt Tooltip zeigt](/assets/2026-06-22/peakboard-designer-control-pane-with-new-component.png)

## Die Komponente verwenden

Sobald die Komponente existiert, ziehen wir sie wie jedes andere Control per Drag-and-drop auf einen Bildschirm. Dort landet sie als vollständige Kopie des Masters und verhält sich auf den ersten Blick wie eine normale Gruppe von Controls. Spannend ist, dass wir innerhalb einer Instanz weiterhin einzelne Controls auswählen und deren Eigenschaften lokal überschreiben können. In unserem Beispiel klicken wir in das Wert-Control einer Kachel und binden es an einen anderen Sensorwert, und dasselbe machen wir mit dem Icon, der Beschriftung, den Farben und allem anderen, was sich vom Master unterscheiden soll.

![ValueTile-Instanz im Peakboard Designer auf dem Temperature Sensor Dashboard, Battery-Kachel an BatV gebunden, Wert 3.151](/assets/2026-06-22/peakboard-designer-component-instances-with-property-overrides.png)

Jede Eigenschaft, die wir an einer Instanz ausdrücklich ändern, wird zu einer lokalen Überschreibung und bleibt so, wie wir sie gesetzt haben. Alles, was wir nicht anfassen, folgt weiterhin dem Master. Der Lohn zeigt sich in dem Moment, in dem wir zurückgehen und den Master bearbeiten: Jede Instanz übernimmt die Änderung automatisch, mit Ausnahme der Eigenschaften, die wir bereits überschrieben haben. Lokale Änderungen bleiben erhalten; der Rest bleibt synchron.

## Ein zweites Beispiel: das Kopfzeilenmenü

Als zweites Beispiel bauen wir ein typisches Kopfzeilenmenü - eine Navigationsleiste, die auf jedem Bildschirm des Projekts identisch aussehen soll, bis auf einen kleinen visuellen Hinweis, auf welcher Seite wir uns gerade befinden. Das vollständige Projekt steht als `ReuseableMenuComponent.pbmx` zum Download bereit. Auf dem Übersichtsbildschirm legen wir die Menüzeile an und machen das Ganze zu einer Komponente.

![HeaderMenu-Komponente im Peakboard Designer mit Overview, Orders, Machines und Announcements über Production KPI Overview](/assets/2026-06-22/peakboard-designer-header-menu-master-component.png)

Auf jedem anderen Bildschirm setzen wir dieselbe Komponente an die gleiche Stelle. Layout, Schriften und Grundfarben werden vom Master übernommen und bleiben automatisch im Gleichschritt. Das Einzige, worin sich jeder Bildschirm unterscheiden muss, ist die Markierung der aktiven Seite. Auf dem Auftragsbildschirm überschreiben wir die Farbe des Eintrags **Order** mit Orange, damit der Werker auf einen Blick sieht, welche Seite er gerade vor sich hat. Die Überschreibung ist lokal; der Master behält seine ursprüngliche Farbe, und jeder Bildschirm ohne Überschreibung bleibt synchron.

![HeaderMenu-Instanz im Peakboard Designer auf dem Screen Production Orders, Orders-Button mit Hintergrund #FFFF9D7A](/assets/2026-06-22/peakboard-designer-header-menu-instance-with-order-highlighted.png)

## Fazit

Custom Components nehmen den eintönigsten Teil der UI-Arbeit - ein Dutzend Bildschirme optisch einheitlich zu halten - und machen daraus ein Problem, das nur einmal gelöst werden muss. Wir gestalten den Master, setzen Instanzen dort ein, wo wir sie brauchen, und überlassen die kleinen Unterschiede, die immer auftauchen, den lokalen Überschreibungen. Wenn sich sechs Monate später eine Markenfarbe ändert oder ein Eckenradius noch einmal auf den Prüfstand kommt, bearbeiten wir den Master, und jeder Bildschirm wird auf einen Schlag aktualisiert. Und genau darum geht es natürlich, wenn wir uns nicht wiederholen.
