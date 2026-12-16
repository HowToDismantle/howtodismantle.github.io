---
title: "Funktionen aus der Ferne mit der Peakboard Hub API aufrufen"
description: "Mit der Peakboard Hub API rufen andere Systeme freigegebene Funktionen auf einer Box auf. Wir lösen einen Alarm mit Dauer aus und fragen seinen Zustand ab."
date: 2025-01-04 00:00:00 +0200
en_url: /peakboard-hub/hub-api/remote-functions/
tags: api peakboardhub peakboardhubapi
image: /assets/2025-01-04/title.png
image_header: /assets/2025-01-04/title_landscape.png
read_more_links:
  - name: Cracking the code - Teil I - Erste Schritte mit der Peakboard Hub API
    url: /de/peakboard-hub/hub-api/erste-schritte/
  - name: Cracking the code - Teil III - Listen mit der Peakboard Hub API lesen und schreiben
    url: /de/peakboard-hub/hub-api/listen/
downloads:
  - name: PeakboardHubAPIFunctions.py
    url: /assets/2025-01-04/PeakboardHubAPIFunctions.py
  - name: AlarmScreen.pbmx
    url: /assets/2025-01-04/AlarmScreen.pbmx 
redirect_from:
  - /de/Cracking-the-code-Teil-II-Funktionen-per-Peakboard-Hub-API-aus-der-Ferne-aufrufen.html
permalink: /de/peakboard-hub/hub-api/funktionen-aufrufen/
---
Die Peakboard Hub API kann freigegebene Funktionen in einer Peakboard-Anwendung auf einer Box aufrufen, sodass ein Fremdsystem über den Hub Aktionen in der Fertigung auslöst. Im zweiten Teil unserer Reihe zur [Hub API](/de/peakboard-hub/hub-api/) starten wir auf einer Box einen Alarm mit einem Parameter für seine Dauer und rufen eine zweite Funktion auf, die meldet, ob der Alarm noch angezeigt wird.

In unserem [ersten Artikel](/de/peakboard-hub/hub-api/erste-schritte/) über die Peakboard Hub API haben wir gezeigt, wie wir einen API-Key bekommen, eine Verbindung zum Hub aufbauen und Informationen über die Boxen abrufen, die mit dem Hub verbunden sind.
Im heutigen Artikel geht es darum, wie wir freigegebene, öffentliche Funktionen auf einer Box von außen aufrufen.

Angenommen, wir betreiben eine Drittanwendung und müssen Leute in unserer Fabrik über etwas informieren. In diesem Fall können wir die Peakboard Hub API aufrufen und den Hub eine Funktion auf einer Peakboard Box ausführen lassen.

In diesem Artikel lösen wir auf der Box einen Alarm aus und übergeben einen Parameter, der festlegt, wie viele Sekunden der Alarm laufen soll. Außerdem verwenden wir eine zweite Funktion, um zu prüfen, ob gerade ein Alarm angezeigt wird. So können wir bestätigen, dass der Alarm korrekt funktioniert.

## Die Peakboard-Anwendung bauen

Die Peakboard-Anwendung ist einfach. In der Mitte des Bildschirms befindet sich eine Textbox:
* Gibt es einen Alarm, zeigt sie die Alarmmeldung in roter Farbe an.
* Gibt es keinen Alarm, zeigt sie "N/A" an.

Mit der Integer-Variable `SecondsLeft` halten wir fest, wie viele Sekunden der Alarm noch weiterläuft.

![Peakboard Designer mit Variable SecondsLeft, Timer1, Funktionen SubmitAlarm und IsAlarmActive und Textfeld txtAlarmText](/assets/2025-01-04/010.png)

Sehen wir uns die erste Funktion an, `SubmitAlarm`. Sie nimmt zwei Parameter entgegen:
* `AlarmTime`, die Anzahl der Sekunden, für die die Alarmmeldung angezeigt wird.
* `AlarmMessage`, ein String mit der eigentlichen Alarmmeldung.

Wird `SubmitAlarm` aufgerufen, zeigt die Textbox die Alarmmeldung an, und die Anzahl der Sekunden wird in der Variable `SecondsLeft` gespeichert.

![Peakboard-Funktion SubmitAlarm mit den Parametern AlarmTime und AlarmMessage und aktivierter Option Shared function](/assets/2025-01-04/020.png)

Die zweite Funktion, `IsAlarmActive`, nimmt keine Parameter entgegen. Sie liefert einen Boolean zurück, der angibt, ob die verbleibende Alarmzeit größer als 0 ist (Alarm aktiv) oder nicht (Alarm inaktiv).

![Peakboard-Funktion IsAlarmActive mit Rückgabetyp Boolean, aktivierter Shared function und If-Block auf SecondsLeft](/assets/2025-01-04/030.png)

Die Funktion im Timer-Event zählt die verbleibende Zeit herunter und setzt den Text wieder auf "N/A", sobald die Zeit abgelaufen ist.

![Peakboard-Skripteditor für Timer1 mit 1000 ms Intervall, der SecondsLeft herunterzählt und den Text auf N/A setzt](/assets/2025-01-04/040.png)

## Die API aufrufen

Wir gehen davon aus, dass die Anwendung auf einer Box läuft und die Box mit dem Hub verbunden ist. Dieser Screenshot zeigt die Box im Hub-Portal:

![Gruppe Dismantle im Peakboard-Hub-Portal mit der Box PB0000PT online mit N/A und der Box PBR1017 im Status querying](/assets/2025-01-04/050.png)

Als Erstes müssen wir uns mit dem Hub verbinden und den API-Key gegen ein Access Token eintauschen, das wir später für die eigentlichen Aufrufe brauchen.

{% highlight python %}
import requests
import sys
import pandas

BaseURL = "https://api.peakboard.com";
APIKey = "XXX";

response = requests.get(BaseURL + "/public-api/v1/auth/token", headers={'apiKey': APIKey})

if response.status_code != 200:
    sys.exit("Unable to obtain a access token, so quitting") 

accesstoken = response.json()["accessToken"]
print("Succesfully authorized until " + response.json()["validUntill"])

mySession = requests.Session()
mySession.headers.update({"Authorization": "Bearer " + accesstoken})
{% endhighlight %}

Als zusätzliche Übung holen wir uns über den Endpunkt `/public-api/v1/box/functions` die Funktionen, die auf unserer Box verfügbar sind. Der Response-Body enthält umfassende Informationen über die Funktionen und ihre Parameter. In unserem Fall brauchen wir nur die Namen der verfügbaren Funktionen.

{% highlight python %}

# Get metadata of the shared functions of a box

response = mySession.get(BaseURL + "/public-api/v1/box/functions?boxId=PB0000PT")

if response.status_code != 200:
    sys.exit("Unable to obtain the functions of a box")

print(response.json())

for item in response.json():
    print(f"Function found: {item['Name']}")
{% endhighlight %}

Die Ausgabe des Codes sieht so aus:

![Konsolenausgabe des Peakboard-Hub-API-Skripts, das die Funktionen SubmitAlarm und IsAlarmActive findet und den Alarm setzt](/assets/2025-01-04/060.png)

Hier die komplette JSON-Antwort mit allen Metadaten. Darin sind die beiden Funktionen mit ihren jeweiligen Ein- und Ausgabeparametern zu sehen:

{% highlight python %}
[ {
      "Name":"SubmitAlarm",
      "Description":"None",
      "ReturnType":"None",
      "Parameters":[
         {
            "ParameterName":"AlarmTime",
            "ParameterType":"Number",
            "Description":"None"
         },
         {
            "ParameterName":"AlarmMessage",
            "ParameterType":"String",
            "Description":"None"
         }
      ]
   },
   {
      "Name":"IsAlarmActive",
      "Description":"None",
      "ReturnType":"Boolean",
      "Parameters":[
         
      ]
   }]
{% endhighlight %}

# Eine Funktion aufrufen

Die Shared Function rufen wir über den Endpunkt `/public-api/v1/box/function` auf. Dabei ist zu sehen, wie eine bestimmte Box über ihren Namen (`boxId`) adressiert wird. Außerdem übergeben wir den Namen der aufzurufenden Funktion zusammen mit den Parametern.

{% highlight python %}
body = {
  "boxId": "PB0000PT",
  "functionName": "SubmitAlarm",
  "parameters": [
    {
      "name": "AlarmTime",
      "value": 10
    },
    {
      "name": "AlarmMessage",
      "value": "We have a serious problem here"
    }
  ]
}

response = mySession.post(BaseURL + "/public-api/v1/box/function", json=body)

if response.status_code != 200:
    sys.exit("Unable to call the function. Return is " + response.reason)

print("Alarm set succesfully....")
{% endhighlight %}

Die zweite Funktion, die wir aufrufen müssen, ist `IsAlarmActive`. Sie hat einen Rückgabewert, der sich aus dem Response-Body lesen lässt. Er ist in kein JSON eingebettet, sondern steht direkt im Body.

{% highlight python %}
## Call a function with return value

body = {
  "boxId": "PB0000PT",
  "functionName": "IsAlarmActive"
}

response = mySession.post(BaseURL + "/public-api/v1/box/function", json=body)

if response.status_code != 200:
    sys.exit("Unable to call the function. Return is " + response.reason)

print(f"Is alarm set? -> {response.text}")
{% endhighlight %}

Hier das Ergebnis in der Konsolenausgabe:

![Konsolenausgabe des Peakboard-Hub-API-Aufrufs der Funktion IsAlarmActive auf der Box mit dem Ergebnis Is alarm set? True](/assets/2025-01-04/070.png)

Und so sieht der eigentliche Alarm auf der Box aus, betrachtet im Peakboard-Hub-Portal:

![Ansicht der Box PB0000PT im Peakboard-Hub-Portal mit AlarmScreen.pbmx und dem roten Alarmtext We have a serious problem here](/assets/2025-01-04/080.png)
