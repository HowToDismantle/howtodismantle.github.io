---
title: OPC-UA-Grundlagen - Erste Schritte mit einem öffentlichen OPC-UA-Server
date: 2023-05-15 12:00:00 +0200
en_url: /OPC-UA-Basics-Getting-started-with-a-public-OPC-UA-server.html
tags: opcua
image: /assets/2023-05-15/title.png
---
OPC UA kann ein kompliziertes Thema sein, aber für alle, die neu in OPC UA einsteigen, ist dieser Artikel der perfekte Ausgangspunkt. Die Mindestvoraussetzungen außer einem installierten Peakboard Designer: keine! Es kann sofort losgehen, denn wir verwenden einen OPC-UA-Server, der öffentlich zugänglich ist.
Auf [opcuaserver.com](http://opcuaserver.com/) gibt es mehr Informationen zu öffentlich verfügbaren Servern. Der Server, den wir verwenden, ist `opc.tcp://opcuaserver.com:48010`.

Die PBMX-Datei steht [hier](/assets/2023-05-15/AirConditionMointoring.pbmx) zum Download bereit.

## Die Serververbindung einrichten

Im Peakboard Designer legen wir eine neue OPC-UA-Datenquelle an.

![Neue OPC-UA-Datenquelle im Peakboard Designer anlegen](/assets/2023-05-15/010.png)

Wir geben einen Namen und die oben genannte URL (`opc.tcp://opcuaserver.com:48010`) ein und klicken auf den Aktualisieren-Button, um die Endpunkte abzurufen. Warum gibt es mehrere Endpunkte? Weil der Server verschiedene Sicherheitsstufen anbietet. Er lässt sich mit oder ohne Authentifizierung und mit unterschiedlich starker Verschlüsselung nutzen. Wir verwenden die einfachste Variante, also "None", und belassen auch die Authentifizierung auf "Anonymous".

![Endpunkte und Authentifizierung der OPC-UA-Datenquelle](/assets/2023-05-15/020.png)

Bevor wir uns mit dem Server verbinden können, brauchen wir ein Zertifikat, mit dem wir uns ausweisen. Falls noch keines vorhanden ist, ist das kein Problem; es lässt sich ganz einfach erstellen. Dazu klicken wir auf "Load client certificates", dann auf "Create", und füllen die grundlegenden Angaben aus. Zum Schluss ein Klick auf "Create", und das war's.

![Ein Client-Zertifikat erstellen](/assets/2023-05-15/030.png)

Mit dem Button "Connect" prüfen wir die Verbindung. Anschließend klicken wir auf "Manage Subscriptions". Wenn alles funktioniert, erscheint eine Hierarchie von Nodes. Jeder OPC-UA-Server bietet solche Nodes an; sie stellen eine hierarchisch organisierte Menge von Datenpunkten dar. Es lohnt sich, ein wenig durch die Hierarchie zu stöbern. Dieser Demo-Server bietet alle möglichen Demodaten mit unterschiedlichen Datentypen zum Experimentieren.

Für unser Beispiel durchsuchen wir die Hierarchie und finden einige `AirConditioner_X`-Nodes. Sie stehen für echte Klimaanlagen mit bestimmten Attributen. `State` gibt an, ob die Klimaanlage ein- oder ausgeschaltet ist, `Temperature` ist die aktuelle Temperatur, und `TemperatureSetPoint` ist die Temperatur, auf die die Klimaanlage eingestellt ist. Das letzte Attribut, das uns interessiert, ist `PowerConsumption`. Ist dieser Wert größer als null, kühlt die Klimaanlage tatsächlich. Wir wählen diese Attribute aus und kehren zum Hauptdialog zurück.

![Die Attribute der Klimaanlage in der Node-Hierarchie auswählen](/assets/2023-05-15/040.png)

Jetzt können wir versuchen, echte Werte vom Server zu bekommen. Ein Klick auf "Enable listener" genügt, und die Zahlen fließen herein. Die aktuelle Temperatur wird alle paar Sekunden aktualisiert. Sobald die Temperatur über den Sollwert steigt, geht der Stromverbrauch nach oben, weil die Klimaanlage anfängt zu arbeiten, um wieder herunterzukühlen.

![Live-Werte vom OPC-UA-Server](/assets/2023-05-15/050.gif)

Nun können wir die Daten tatsächlich nutzen. Die Details des Dashboards lassen sich in der PBMX-Datei zum Download nachvollziehen. Es verwendet einige Kacheln, um die Daten darzustellen. Das Dashboard enthält außerdem eine zweite Klimaanlage (gleiches Muster, nur andere Nodes) und ein Icon-Control, das mithilfe von bedingter Formatierung seine Farbe ändert (ohne Skript).
In [diesem Artikel](/de/Bedingte-Formatierung-mit-Icons-fuer-Maschinenzustaende-ohne-Skript-ohne-Code.html) gibt es mehr zur bedingten Formatierung.
Jedes Mal, wenn der Stromverbrauch steigt (die Anlage kühlt tatsächlich), leuchtet die Schneeflocke in einer kräftigen Farbe auf.

![Das Dashboard mit Kacheln und Schneeflocken-Icon](/assets/2023-05-15/060.png)

Und so sieht das Ganze in der Praxis aus.

![Das Klimaanlagen-Dashboard im Einsatz](/assets/2023-05-15/title.png)
