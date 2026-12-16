---
title: "Peakboard Box aus der Ferne herunterfahren"
description: "Peakboard Boxen müssen nicht rund um die Uhr laufen. Wir fahren sie auf drei Wegen herunter: per Timer-Skript, freigegebener Funktion und Netzwerkstecker."
date: 2023-10-29 12:00:00 +0200
en_url: /administration/remote-management/remote-shutdown/
tags: administration
image: /assets/2023-10-29/title.png
read_more_links:
  - name: Wake me up before you go - Zwei praktische Wege, eine Peakboard Box per Wake-on-LAN zu starten
    url: /de/administration/fernwartung/wake-on-lan/
downloads:
  - name: ShutdownTimer.pbmx
    url: /assets/2023-10-29/ShutdownTimer.pbmx
redirect_from:
  - /de/Gute-Nacht-Geschichten-Drei-Wege-eine-Peakboard-Box-aus-der-Ferne-herunterzufahren.html
permalink: /de/administration/fernwartung/herunterfahren/
---
Eine Peakboard Box lässt sich auf drei Wegen herunterfahren, ohne den Stecker zu ziehen: mit einem Timer-Skript in der Anwendung, das sie zu einer festen Uhrzeit herunterfährt, mit einer freigegebenen Funktion, die ein anderes System aufruft, oder mit einem schaltbaren Netzwerkstecker. In diesem Artikel bauen wir alle drei. Wie die Box wieder startet, zeigt der Artikel zu [Wake-on-LAN](/de/administration/fernwartung/wake-on-lan/).

Peakboard Boxen hängen oft über Kopf in großen Werkshallen oder Lagern. Rund um die Uhr laufen müssen sie aber nicht. Werden sie nicht gebraucht, können sie genauso gut ausgeschaltet werden. In diesem Artikel stellen wir drei praktische Wege vor, eine Peakboard Box herunterzufahren, ohne den Stecker zu ziehen.

Es gibt außerdem einen Artikel darüber, [wie sich eine Peakboard Box wieder aufwecken lässt](/de/administration/fernwartung/wake-on-lan/).

## Methode 1 - Ein Timer-Skript

Die erste Methode kommt mit den Bordmitteln des Peakboard Designers aus. Wir legen einfach eine Timer-Datenquelle im Projekt an und fügen ein Timer-Skript hinzu (siehe Screenshot unten).

Das Skript ist ziemlich einfach: Es prüft nur, ob die gewünschte Uhrzeit zum Herunterfahren bereits überschritten ist. Endet die Schicht zum Beispiel um 21 Uhr, kann das Skript prüfen, ob die aktuelle Uhrzeit nach `2130` (also 21:30 Uhr) liegt.

Ist der Zeitpunkt erreicht, sendet das Skript einen Befehl zum Herunterfahren. Dieser Befehl steht als Building Block zur Verfügung. Wer lieber reines LUA schreibt, kann `peakboard.shutdown(X)` verwenden, wobei `X` die Anzahl der Sekunden ist, die bis zum tatsächlichen Herunterfahren der Box gewartet wird.

![Peakboard-Designer-Timerskript Timer1 löst shutdown in 10 Sekunden aus, sobald MyTime im Format HHmm größer als 2130 ist](/assets/2023-10-29/010.png)

In der offiziellen Peakboard-Dokumentation gibt es einen [Artikel](https://help.peakboard.com/scripting/en-quick-tipp-restart.html), der einen etwas anderen Ansatz für ein zeitgesteuertes Skript zum Herunterfahren zeigt. Je nach Anwendungsfall kann diese Alternative die bessere Wahl sein.

## Methode 2 - Eine globale Shared Function

Hier verwenden wir denselben Building Block bzw. dieselbe LUA-Funktion wie zuvor. Allerdings packen wir sie in eine globale Funktion, die nicht nur global, sondern auch geteilt (shared) ist. Das bedeutet, dass die Peakboard Box einen REST-Endpunkt bereitstellt, der von außen aufgerufen werden kann.

![Peakboard-Designer-Funktionseinstellungen für ShutMeDown mit aktivierter Option Shared function und der REST-Endpunkt-URL](/assets/2023-10-29/020.png)

![Peakboard-Designer-Bausteine der Funktion ShutMeDown mit shutdown in 10 Sekunden und dem Text Shutdown in progress](/assets/2023-10-29/030.png)

Dieser öffentliche Endpunkt lässt sich über die Weboberfläche (Web Access) aufrufen.

![Web-Zugriff der Peakboard Box PB0000PT mit Screenshot-Vorschau und der Kachel ShutMeDown unter Global Functions](/assets/2023-10-29/040.png)

Er kann aber auch von Drittanwendungen aufgerufen werden. Wie im folgenden Screenshot zu sehen ist, lautet der Endpunkt der Funktion:

{% highlight url %}
https://<MyBox>:40405/api/functions/ShutMeDown
{% endhighlight %}

Dabei müssen Basic-Credentials (Benutzer und Passwort der Box) mitgegeben werden. Außerdem muss der Aufruf ein HTTP-POST-Request sein. HTTP GET wird für den Aufruf einer Funktion nicht unterstützt.

Im POST-Request muss zudem ein leerer JSON-String (`{ }`) übergeben werden. Der folgende Postman-Screenshot zeigt ein Beispiel für einen gültigen Aufruf.

![Postman-POST-Request an den Endpunkt api/functions/ShutMeDown der Peakboard Box mit leerem JSON-Body und Antwort 200 OK](/assets/2023-10-29/045.png)

Diese Funktionen lassen sich auch in jede Systemlandschaft und jedes Administrations- oder Monitoring-Tool einbinden, das im Unternehmen ohnehin schon im Einsatz ist. Solche Tools unterstützen REST-Aufrufe in der Regel von Haus aus.

## Methode 3 - Eine Netzwerksteckdose

Manche erinnern sich vielleicht an den [Artikel über den Einsatz eines Shelly Plugs](/de/hardware/shelly/plug-s/). Darin geht es darum, wie sich der Stromverbrauch überwachen und der Strom mit einem Shelly Plug ein- und ausschalten lässt.

Es liegt nahe, mit einem Shelly Plug nicht nur eine Peakboard Box, sondern auch den Bildschirm aus- oder einzuschalten. Ist der Plug eingesteckt, genügt ein Webbrowser, um ihn über diese URL auszuschalten:

{% highlight url %}
http://<MyShellyPlugIP>//relay/0?turn=off
{% endhighlight %}

Natürlich lässt sich auf diese Weise auch wieder einschalten.

Wer Geräte wie Shelly für den industriellen Einsatz für ungeeignet hält, hat vielleicht recht. Für ein robusteres Gerät bieten sich Helfer wie diese Netzwerksteckdose an:

[https://www.reichelt.de/pdu-1-x-schutzkontakt-gude-1105-1-p286109.html](https://www.reichelt.de/pdu-1-x-schutzkontakt-gude-1105-1-p286109.html)

Oder man verzichtet ganz auf die Netzwerkinfrastruktur und nutzt eine funkgesteuerte Steckdose wie diese:

[https://www.amazon.de/Sonsonai-Sockets-Controls-Decoration-Programmable/dp/B09GLSN1G3/ref=sr_1_1_sspa?crid=3L75E3G7J9NDL](https://www.amazon.de/Sonsonai-Sockets-Controls-Decoration-Programmable/dp/B09GLSN1G3/ref=sr_1_1_sspa?crid=3L75E3G7J9NDL)
