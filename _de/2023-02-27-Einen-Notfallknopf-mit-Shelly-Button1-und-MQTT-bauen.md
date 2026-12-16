---
title: "MQTT-Button mit dem Shelly Button1 und Peakboard"
description: "Ein MQTT-Button mit dem Shelly Button1: Einfacher, doppelter und langer Druck gehen als JSON an einen MQTT-Broker, Peakboard macht daraus drei Alarmstufen."
date: 2023-02-27 12:00:00 +0200
en_url: /mqtt/mqtt-button/
tags: mqtt hardware
image: /assets/2023-02-27/title.jpg
read_more_links:
  - name: Shelly Button1 bei Amazon
    url: https://www.amazon.de/Shelly-Button1-wei%C3%9F/dp/B08V22GWJS?th=1
  - name: API-Dokumentation des Shelly Button1 (Englisch)
    url: https://shelly-api-docs.shelly.cloud/gen1/#shelly-button1-overview
downloads:
  - name: ShellyButtonMQTT.pbmx
    url: /assets/2023-02-27/ShellyButtonMQTT.pbmx
redirect_from:
  - /de/Einen-Notfallknopf-mit-Shelly-Button1-und-MQTT-bauen.html
permalink: /de/mqtt/mqtt-button/
---
Ein MQTT-Button ist ein Taster, der bei jedem Druck eine Nachricht per [MQTT](/de/mqtt/) verschickt: Der Shelly Button1 meldet einfachen, doppelten und langen Druck als JSON an einen [Broker](/de/mqtt/mqtt-broker/), und eine Peakboard-Anwendung abonniert das Topic und schaltet ohne eine Zeile Code zwischen drei Alarmstufen um.

In [einem anderen Artikel](/de/hardware/shelly/plug-s/) haben wir uns einige Grundlagen rund um die Produkte von [Shelly](https://www.shelly.cloud/) angesehen.

In diesem Artikel bauen wir mit einem Shelly Button1 ein Alarmsystem. Per Knopfdruck lassen sich zwei Notfallstufen an eine Peakboard-Anwendung senden und anschließend wieder auf den Normalzustand zurücksetzen. In einer professionellen Umgebung ließe sich mit diesem Muster zum Beispiel eine Möglichkeit schaffen, Hilfe zu rufen, fehlendes Material an einer Montagelinie anzufordern usw.

## Die Weboberfläche des Shelly Button1

Wie der Shelly Button ins lokale WLAN eingebunden wird, steht in der [offiziellen Dokumentation](https://www.shelly.cloud/documents/user_guide/shelly_button_1.pdf). Danach rufen wir die Weboberfläche des Buttons auf, um ihn zu konfigurieren.
Unter _Actions_ lassen sich hinter die verschiedenen Tastendruck-Ereignisse (einfach, doppelt, dreifach, lang) HTTP-Aufrufe legen. Das wäre ideal, um den Shelly Button eine externe Peakboard-Funktion aufrufen zu lassen - dann wären wir in wenigen Minuten fertig. Das Problem: Eine externe Peakboard-Funktion muss per HTTP POST aufgerufen werden, Shelly unterstützt aber nur HTTP GET. Leider lässt sich das nicht lösen, es sei denn, man schaltet eine zusätzliche Schicht dazwischen, die den HTTP-GET-Aufruf in einen HTTP-POST-Aufruf umwandelt. Wir suchen uns also eine andere Möglichkeit und lassen diese Funktion links liegen.

![Weboberfläche des Shelly Button1 mit den Actions für HTTP-Aufrufe, die eine Peakboard-Funktion nicht direkt erreichen](/assets/2023-02-27/010.png)

## MQTT beim Shelly konfigurieren

Die zweitbeste Möglichkeit ist, Peakboard und Shelly über MQTT kommunizieren zu lassen. In der Weboberfläche des Shelly erreichen wir den MQTT-Bereich über _Internet & Security_ und _ADVANCED - DEVELOPER SETTINGS_. Wie im Screenshot zu sehen ist, verwenden wir den MQTT-Broker Mosquitto für den Nachrichtenaustausch und aktivieren MQTT.

![MQTT-Einstellungen des Shelly Button1 mit aktiviertem MQTT und dem Broker test.mosquitto.org:1883 für Ereignisse an Peakboard](/assets/2023-02-27/020.png)

Sobald MQTT aktiviert ist, sendet der Button Statusnachrichten an den MQTT-Broker. Das Topic lautet `shellies/shellybutton1-<deviceid>/input_event/0`. Die Device-ID hängt vom jeweiligen Button ab und ist unter _Settings_ -> _Device Info_ zu finden. Die JSON-Nachricht sieht so aus:

{% highlight json %}
{
    "event":"S",
    "event_cnt":2
}
{% endhighlight %}

Das Event kann _S_ für einen einfachen Klick, _SS_ für einen Doppelklick oder _L_ für einen langen Klick sein. Das Attribut _event_cnt_ zählt die Klicks seit dem letzten Neustart des Buttons. Mehr Informationen brauchen wir nicht, um weiterzumachen.

## Die Peakboard-Anwendung bauen

Auf der Peakboard-Seite passiert die Magie in einer MQTT-Datenquelle. Wir verbinden uns mit dem bekannten MQTT-Broker. Das zu abonnierende Topic haben wir oben erklärt, und wir geben einen Pfad an, der auf den _event_-Node im JSON zeigt. So müssen wir uns nicht darum kümmern, wie aus dem JSON verwertbare Informationen werden. In den Vorschaudaten ist zu sehen, dass der Wert _SS_ für den Doppelklick extrahiert und angezeigt wird.

![Peakboard-MQTT-Datenquelle abonniert das Topic des Shelly Buttons mit Datenpfad event, der MQTT Tester zeigt SS](/assets/2023-02-27/030.png)

Die eigentliche Visualisierung übernimmt ein Icon-Control. Das Umschalten zwischen den drei Zuständen erledigt eine bedingte Formatierung - also kein Code, keine Skripte und keine Bausteine.

![Peakboard Designer mit einem Icon-Control, das ein grünes Häkchen zeigt, und drei angewendeten bedingten Formatierungen](/assets/2023-02-27/040.png)
![Peakboard-Regel Warning der bedingten Formatierung zeigt ein Warnsymbol, wenn das MQTT-Ereignis S für Einfachdruck ist](/assets/2023-02-27/050.png)
![Peakboard-Regel der bedingten Formatierung zeigt ein Krankenwagen-Symbol, wenn das MQTT-Ereignis SS für Doppeldruck ist](/assets/2023-02-27/051.png)
![Peakboard-Regel der bedingten Formatierung zeigt ein grünes Häkchen, wenn das MQTT-Ereignis L für einen langen Druck ist](/assets/2023-02-27/052.png)

Zum Schluss ist hier zu sehen, wie das Board in der Praxis funktioniert.

{% include youtube.html id="sALXrWVR7f8" %}
