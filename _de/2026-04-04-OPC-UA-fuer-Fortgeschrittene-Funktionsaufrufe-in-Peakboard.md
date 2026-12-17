---
title: "OPC-UA-Methoden aus Peakboard aufrufen"
description: "OPC-UA-Methoden sind Funktionen auf einem OPC-UA-Server. Wir erklären Objekt- und Methodenknoten und Node-IDs und rufen Methoden per Baustein in Peakboard auf."
date: 2026-04-04 00:00:00 +0000
en_url: /opc-ua/opc-ua-methods/
tags: opcua
image: /assets/2026-04-04/title.png
image_header: /assets/2026-04-04/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um OPC UA
    url: /de/opc-ua/
downloads:
  - name: OPCUAMethods.pbmx
    url: /assets/2026-04-04/OPCUAMethods.pbmx
redirect_from:
  - /de/OPC-UA-Grundlagen-Klimaanlage-per-OPC-UA-Funktionsaufruf-ein-und-ausschalten.html
  - /de/OPC-UA-fuer-Fortgeschrittene-Funktionsaufrufe-in-Peakboard.html
permalink: /de/opc-ua/opc-ua-methoden/
---
Eine OPC-UA-Methode ist eine Funktion, die ein [OPC-UA](/de/opc-ua/)-Server an einem seiner Objekte anbietet, etwa eine Maschine starten oder einen Tank füllen, und ein Client ruft sie mit der Node-ID des Objekts, der Node-ID der Methode und gegebenenfalls Eingabeargumenten auf. Seit Version 4.2 ruft Peakboard OPC-UA-Methoden mit den Bausteinen Call method und Call method with return value auf, ganz ohne Lua.

Die zugehörige [pbmx](/assets/2026-04-04/OPCUAMethods.pbmx)-Datei steht zum Download bereit. Sie ist voll funktionsfähig und nutzt einen öffentlichen OPC UA Server. Koffein nicht inklusive.


## Was ist eine OPC-UA-Methode?

Im Adressraum eines OPC-UA-Servers ist alles ein Knoten. Variablenknoten enthalten Werte wie eine Temperatur, Objektknoten fassen zusammengehörige Knoten zusammen, zum Beispiel alles zu einer Klimaanlage, und Methodenknoten sind Funktionen, die an einem Objekt hängen. OPC-UA-Browser wie [UaExpert](https://www.unified-automation.com/products/development-tools/uaexpert.html) zeigen Methoden mit einem rosafarbenen Kästchen-Icon.

Für den Aufruf einer Methode braucht ein Client zwei Node-IDs: die ID des Objekts, zu dem die Methode gehört, und die ID der Methode selbst. Eine Node-ID besteht aus einem Namespace-Index und einem Bezeichner. Auf dem Demo-Server `opc.tcp://opcuaserver.com:48010` aus unserem [Artikel zum öffentlichen OPC-UA-Server](/de/opc-ua/opc-ua-testserver/) heißt das Objekt der Klimaanlage `ns=3;s=AirConditioner_1` und seine Startmethode `ns=3;s=AirConditioner_1.Start`. Wie Funktionen in einer Programmiersprache können Methoden Eingabeargumente annehmen und Ausgabeargumente zurückgeben.

![UaExpert-Attributbereich mit der NodeId ns=3;s=AirConditioner_1 eines Objektknotens, die Peakboard für Methodenaufrufe nutzt](/assets/2023-06-01/030.png)

Bis Peakboard 4.2 brauchte ein Methodenaufruf eine Zeile Lua mit genau diesen beiden Node-IDs. Heute durchsuchen die Bausteine die Methoden einer Datenquelle direkt, wie das folgende Beispiel zeigt.

## Die Voraussetzungen

In unserem Beispiel verwenden wir den öffentlich verfügbaren OPC UA Server `opc.tcp://opcuademo.sterfive.com:26543`. Er bietet viele spannende Nodes und Anwendungen zum Ausprobieren. Wir entscheiden uns für `DeviceSet/CoffeeMaschineB`, der eine voll funktionsfähige Kaffeemaschine simuliert - leider immer noch nur virtuell. Im Verzeichnis `Parameters` finden sich einige interessante Attribute, die wir später in unserer kleinen Kaffeemaschinen-Oberfläche anzeigen.

![Peakboard-Dialog Edit OPC UA data mit Knotenauswahl, die Parameter von CoffeeMachineB wie WaterTankLevel abonniert](/assets/2026-04-04/opcua-coffee-parameters.png)

In einer einfachen Oberfläche zeigen wir nur den Füllstand von Wassertank und Milchtank sowie zwei Textfelder mit Statusinformationen an. Minimalismus trifft Koffein, und unser Kaffeemaschinen-Dashboard ist einsatzbereit.

![Peakboard Designer mit Buttons Make Americano und Fill Tank sowie einer Watertank-Kachel, gebunden an Sterfive WaterTankLevel](/assets/2026-04-04/opcua-coffee-ui-example.png)


## Die OPC-UA-Funktionen

Werfen wir einen Blick auf die Building Blocks hinter der Funktion `Fill Tank`. Im entsprechenden Building Block durchsuchen wir über die Wertehilfe alle verfügbaren Funktionen einer Datenquelle. Wir wählen `Fill Tank` aus. Das war's! Jetzt wird die Funktion ausgeführt, sobald der Button gedrückt wird. Kein geheimer Händedruck mehr nötig.

![Peakboard Building Block Call method für die Sterfive-Verbindung, FillTank im OPC-UA-Knotenbrowser unter MethodSet ausgewählt](/assets/2026-04-04/opcua-fill-tank-function.png)

Sehen wir uns nun das Kaffeekochen an. Die zugehörige Funktion heißt `MakeCoffee`. Sie erwartet einen Parameter, der das Rezept für den Vorgang festlegt. In unserem Beispiel nehmen wir einfach schwarzen Kaffee - "Americano". Wir bekommen sogar eine Rückmeldung von der Maschine. Die Antwort ist ein JSON-String, denn offenbar sprechen heutzutage sogar Kaffeemaschinen JSON.

![Peakboard Building Block ruft die OPC-UA-Methode MakeCoffee auf CoffeeMachineB mit dem Parameter RecipeName Americano auf](/assets/2026-04-04/opcua-makecoffee-function.png)

Das zurückgegebene JSON besteht aus einem Array. Das erste Element ist nur eine boolesche Variable, die anzeigt, ob das Kaffeekochen erfolgreich gestartet wurde. Das zweite Element enthält eine ausführliche Fehlermeldung, falls der Vorgang nicht ausgeführt werden kann. Bei einem erfolgreichen Start wäre das `[true,[]]`, und ein Beispiel für ein Problem könnte `[false,["not enough water"]]` sein.

![Peakboard-Block Call method with return value speichert das Ergebnis von MakeCoffee mit RecipeName Americano in returnjson](/assets/2026-04-04/opcua-json-return-example.png)

In den folgenden Schritten müssen wir uns um den komplexen Rückgabewert kümmern. Wir verwenden einfach den JPath Building Block, um die beiden Informationselemente zu trennen und zu extrahieren. Der JPath-Ausdruck für das erste Element lautet `$[0]`, für die Fehlermeldung `$[1][0]`. Der folgende Screenshot zeigt, wie der Rückgabewert entsprechend verarbeitet wird.

![Peakboard Building Blocks lesen per JSON-Pfad Erfolgsflag und Fehlermeldung aus der MakeCoffee-Rückgabe und zeigen sie an](/assets/2026-04-04/opcua-jpath-extraction.png)


## Ergebnis

Das Video zeigt unsere Kaffeemaschinen-Oberfläche in Aktion. Beim ersten Klick bekommen wir eine positive Antwort. Klicken wir aber ein zweites Mal, während der erste Vorgang noch nicht abgeschlossen ist, verweigert die Maschine den Start eines neuen. Auch virtuelle Kaffeemaschinen brauchen mal eine Pause!

![Animiertes Peakboard-Dashboard der Kaffeemaschine mit Buttons Make Americano und Fill Tank und Füllständen Watertank und Milk](/assets/2026-04-04/opcua-coffee-ui-demo.gif)

