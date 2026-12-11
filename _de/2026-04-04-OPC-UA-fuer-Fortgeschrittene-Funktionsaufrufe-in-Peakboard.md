---
title: OPC UA für Fortgeschrittene - Funktionsaufrufe in Peakboard
date: 2026-04-04 00:00:00 +0000
en_url: /Advanced-OPC-UA-Function-Calls-in-Peakboard.html
tags: opcua
image: /assets/2026-04-04/title.png
image_header: /assets/2026-04-04/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um OPC UA (Englisch)
    url: /category/opcua
  - name: OPC-UA-Grundlagen - Klimaanlage per OPC-UA-Funktionsaufruf ein- und ausschalten
    url: /de/OPC-UA-Grundlagen-Klimaanlage-per-OPC-UA-Funktionsaufruf-ein-und-ausschalten.html
downloads:
  - name: OPCUAMethods.pbmx
    url: /assets/2026-04-04/OPCUAMethods.pbmx
---

Treue Langzeitleser dieses Blogs erinnern sich vielleicht an einen Artikel aus dem Juni 2023 darüber, [wie man OPC-UA-Funktionen aufruft](/de/OPC-UA-Grundlagen-Klimaanlage-per-OPC-UA-Funktionsaufruf-ein-und-ausschalten.html). Damals haben wir mit einem externen OPC UA Client namens UaExpert die richtige Node-ID aufgespürt und dann etwas LUA-Code geschrieben, um die Funktion an der Klimaanlage auszulösen. Mit dem aktuellen Release 4.2, das Anfang 2026 erschienen ist, sind diese Zeiten endlich vorbei! Der Peakboard Designer unterstützt jetzt vollständig den Aufruf von OPC-UA-Funktionen über Building Blocks. Das sehen wir uns jetzt kurz an.

Die zugehörige [pbmx](/assets/2026-04-04/OPCUAMethods.pbmx)-Datei steht zum Download bereit. Sie ist voll funktionsfähig und nutzt einen öffentlichen OPC UA Server. Koffein nicht inklusive.


## Die Voraussetzungen

In unserem Beispiel verwenden wir den öffentlich verfügbaren OPC UA Server `opc.tcp://opcuademo.sterfive.com:26543`. Er bietet viele spannende Nodes und Anwendungen zum Ausprobieren. Wir entscheiden uns für `DeviceSet/CoffeeMaschineB`, der eine voll funktionsfähige Kaffeemaschine simuliert - leider immer noch nur virtuell. Im Verzeichnis `Parameters` finden sich einige interessante Attribute, die wir später in unserer kleinen Kaffeemaschinen-Oberfläche anzeigen.

![Screenshot der Parameter der OPC-UA-Kaffeemaschine](/assets/2026-04-04/opcua-coffee-parameters.png)

In einer einfachen Oberfläche zeigen wir nur den Füllstand von Wassertank und Milchtank sowie zwei Textfelder mit Statusinformationen an. Minimalismus trifft Koffein, und unser Kaffeemaschinen-Dashboard ist einsatzbereit.

![Beispiel für die Peakboard-Oberfläche der Kaffeemaschine](/assets/2026-04-04/opcua-coffee-ui-example.png)


## Die OPC-UA-Funktionen

Werfen wir einen Blick auf die Building Blocks hinter der Funktion `Fill Tank`. Im entsprechenden Building Block durchsuchen wir über die Wertehilfe alle verfügbaren Funktionen einer Datenquelle. Wir wählen `Fill Tank` aus. Das war's! Jetzt wird die Funktion ausgeführt, sobald der Button gedrückt wird. Kein geheimer Händedruck mehr nötig.

![Beispiel für die OPC-UA-Funktion Fill Tank in Peakboard](/assets/2026-04-04/opcua-fill-tank-function.png)

Sehen wir uns nun das Kaffeekochen an. Die zugehörige Funktion heißt `MakeCoffee`. Sie erwartet einen Parameter, der das Rezept für den Vorgang festlegt. In unserem Beispiel nehmen wir einfach schwarzen Kaffee - "Americano". Wir bekommen sogar eine Rückmeldung von der Maschine. Die Antwort ist ein JSON-String, denn offenbar sprechen heutzutage sogar Kaffeemaschinen JSON.

![Beispiel für die OPC-UA-Funktion MakeCoffee in Peakboard](/assets/2026-04-04/opcua-makecoffee-function.png)

Das zurückgegebene JSON besteht aus einem Array. Das erste Element ist nur eine boolesche Variable, die anzeigt, ob das Kaffeekochen erfolgreich gestartet wurde. Das zweite Element enthält eine ausführliche Fehlermeldung, falls der Vorgang nicht ausgeführt werden kann. Bei einem erfolgreichen Start wäre das `[true,[]]`, und ein Beispiel für ein Problem könnte `[false,["not enough water"]]` sein.

![Beispiel für den JSON-Rückgabewert einer OPC-UA-Funktion in Peakboard](/assets/2026-04-04/opcua-json-return-example.png)

In den folgenden Schritten müssen wir uns um den komplexen Rückgabewert kümmern. Wir verwenden einfach den JPath Building Block, um die beiden Informationselemente zu trennen und zu extrahieren. Der JPath-Ausdruck für das erste Element lautet `$[0]`, für die Fehlermeldung `$[1][0]`. Der folgende Screenshot zeigt, wie der Rückgabewert entsprechend verarbeitet wird.

![JPath-Extraktion für eine OPC-UA-Funktion in Peakboard](/assets/2026-04-04/opcua-jpath-extraction.png)


## Ergebnis

Das Video zeigt unsere Kaffeemaschinen-Oberfläche in Aktion. Beim ersten Klick bekommen wir eine positive Antwort. Klicken wir aber ein zweites Mal, während der erste Vorgang noch nicht abgeschlossen ist, verweigert die Maschine den Start eines neuen. Auch virtuelle Kaffeemaschinen brauchen mal eine Pause!

![Demo-GIF der Peakboard-Kaffeemaschinen-Oberfläche](/assets/2026-04-04/opcua-coffee-ui-demo.gif)

