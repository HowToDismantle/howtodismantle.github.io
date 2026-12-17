---
title: "Ereignisgesteuerte Datenquellen in eigenen Peakboard-Extensions"
seo_title: "Ereignisgesteuerte Datenquellen in Peakboard-Extensions"
description: "Teil 4 zu eigenen Peakboard-Extensions: Wir bauen eine ereignisgesteuerte Datenquelle, die neue Daten an die App liefert, sobald eine Nachricht eintrifft."
date: 2026-02-15 00:00:00 +0000
en_url: /development/extensions/event-triggered-data-sources/
tags: dev
image: /assets/2026-02-15/title.png
image_header: /assets/2026-02-15/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Entwicklung
    url: /de/entwicklung/
downloads:
  - name: Source code for this article
    url: https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2026-02-15/PushExtension/
redirect_from:
  - /de/Plug-in-Baby-Der-ultimative-Leitfaden-fuer-eigene-Peakboard-Extensions-Ereignisgesteuerte-Datenquellen.html
permalink: /de/entwicklung/extensions/ereignisgesteuerte-datenquellen/
---
Eine ereignisgesteuerte Datenquelle wartet nicht auf ein zeitgesteuertes Neuladen: Sie liefert neue Daten in die Peakboard-Anwendung, sobald eine Nachricht eintrifft, so wie es die MQTT-Datenquelle tut. In diesem vierten Teil unserer Serie klären wir die Begriffe, bauen eine solche Datenquelle in einer eigenen Extension und simulieren eingehende Nachrichten. Die Funktionen einer Datenquelle behandelt [Teil 3](/de/entwicklung/extensions/funktionen/).

Dieser Artikel ist der vierte Teil unserer Serie über eigene Peakboard-Extensions:

* [Teil I - Die Grundlagen](/de/entwicklung/extensions/grundlagen/)
* [Teil II - Parameter und Benutzereingaben](/de/entwicklung/extensions/parameter/)
* [Teil III - Eigene Funktionen](/de/entwicklung/extensions/funktionen/)
* [Teil IV - Ereignisgesteuerte Datenquellen](/de/entwicklung/extensions/ereignisgesteuerte-datenquellen/)

In Teil eins dieser Serie haben wir die Grundlagen eigener Peakboard-Extensions erklärt. In Teil zwei haben wir gezeigt, wie sich eine eigene Datenquelle um Konfigurationsoptionen erweitern lässt. In Teil drei ging es darum, Funktionen für eine eigene Datenquelle anzulegen.

Im heutigen Artikel zeigen wir, wie eine **ereignisgesteuerte Datenquelle** entsteht. Voraussetzung sind [Teil eins](/de/entwicklung/extensions/grundlagen/) und [Teil zwei](/de/entwicklung/extensions/parameter/) dieser Serie.

## Begriffe

Zuerst klären wir zwei Begriffe:
* **Datenquelle:** Eine Komponente in einer Peakboard-Anwendung, die Daten von einer tatsächlichen Quelle holt und sie der Anwendung zur Verfügung stellt. Beispiele: SAP-Datenquelle, Siemens-S7-Datenquelle.
* **Tatsächliche Quelle:** Ein System oder Gerät, das Peakboard mit Daten versorgt. Beispiele: ein SAP-System, eine physische Siemens-S7-Steuerung.

Anders gesagt: Eine **tatsächliche Quelle** liefert Daten an eine **Datenquelle:**
```
┌───────────────────┐              ┌─────────────────┐
│   Actual Source   │ --- data --> │   Data Source   │
└───────────────────┘              └─────────────────┘
                                      Peakboard App
```

## Ereignisgesteuerte Datenquellen

In Peakboard gibt es zwei Arten von Datenquellen:
* Abfragebasierte Datenquellen.
* Ereignisgesteuerte Datenquellen.

Die meisten Datenquellen sind **abfragebasiert**. Diese Art von Datenquelle fragt die tatsächliche Quelle nach neuen Daten ab. Die Abfragen können manuell ausgelöst werden (z. B. tippt der Benutzer auf einen Button), durch einen Timer (z. B. alle 10 Sekunden eine Abfrage) oder durch ein Skript (z. B. ein Skript, das eine Abfrage sendet, wenn eine bestimmte Bedingung erfüllt ist).

Einige wenige Datenquellen sind dagegen **ereignisgesteuert**. Bei dieser Art von Datenquelle entscheidet die tatsächliche Quelle, wann sie Daten an die Datenquelle sendet. Die Datenquelle hat keinen Einfluss darauf, wann neue Daten eintreffen - ihre einzige Aufgabe ist es, zuzuhören und darauf zu warten, dass die tatsächliche Quelle Daten sendet.

Ein Beispiel für eine ereignisgesteuerte Datenquelle ist die MQTT-Datenquelle. Sie fragt den MQTT-Server (die tatsächliche Quelle) nie nach neuen Daten ab. Stattdessen registriert sich die MQTT-Datenquelle einfach beim MQTT-Server. Immer wenn der Server eine neue Nachricht zu versenden hat, schickt er sie an die MQTT-Datenquelle. Gibt es keine neuen Nachrichten, passiert nichts.


## Eine ereignisgesteuerte Datenquelle anlegen

Jetzt legen wir eine einfache ereignisgesteuerte Datenquelle an, die Nachrichten entgegennimmt.

Zuerst folgen wir den [üblichen Schritten zum Anlegen einer eigenen Datenquelle](/de/entwicklung/extensions/grundlagen/). Der einzige Unterschied: Wir setzen das Attribut `SupportsPushOnly` auf `true`. Damit weiß der Peakboard Designer, dass es sich um eine ereignisgesteuerte Datenquelle handelt.

Außerdem fügen wir einen mehrzeiligen Textparameter namens `MyMessages` hinzu. Er legt fest, welche Nachrichten die tatsächliche Quelle an unsere Datenquelle senden kann.

{% highlight csharp %}
protected override CustomListDefinition GetDefinitionOverride()
{
    return new CustomListDefinition
    {
        ID = "PushMessageCustomList",
        Name = "Push Message List",
        Description = "A custom list for push messages",
        PropertyInputPossible = true,
        PropertyInputDefaults = { new CustomListPropertyDefinition { Name = "MyMessages", Value = "Today is a great day to start something new.\nKeep going — you're closer than you think.\nSmall steps lead to big results.\nBelieve in the process — you're on track.", TypeDefinition = TypeDefinition.String.With(multiLine: true) } },
        SupportsPushOnly = true
    };
}
{% endhighlight %}

Als Nächstes legen wir die beiden Spalten fest, die unsere Datenquelle zurückliefert:
1. `TimeStamp`, der Zeitpunkt, zu dem die Nachricht empfangen wurde.
1. `Message`, die empfangene Nachricht.

{% highlight csharp %}
protected override CustomListColumnCollection GetColumnsOverride(CustomListData data)
{
    var columns = new CustomListColumnCollection();
    columns.Add(new CustomListColumn("TimeStamp", CustomListColumnTypes.String));
    columns.Add(new CustomListColumn("Message", CustomListColumnTypes.String));
    return columns;
}
{% endhighlight %}

## Den Nachrichtenempfang simulieren

Eine echte tatsächliche Quelle zu implementieren, wäre für eine Demo unnötig kompliziert. Stattdessen lassen wir unsere Datenquelle so tun, als würde sie jede Sekunde eine zufällige Nachricht empfangen.

Dazu erzeugt unsere Datenquelle einen [`Timer`](https://learn.microsoft.com/en-us/dotnet/api/system.threading.timer?view=net-10.0). Dieser `Timer` läuft in einem eigenen Thread und schiebt zufällige Nachrichten (ausgewählt aus den Nachrichten in `MyMessages`) in die Ausgabe der Datenquelle.

Das dient natürlich nur der Demonstration. In der Praxis gäbe es eine tatsächliche Quelle, mit der sich die Datenquelle verbindet.

### Den `Timer` anlegen

Zuerst implementieren wir die Funktion `SetupOverride()`. Sie läuft beim Start der Peakboard-Anwendung, und hier legen wir den `Timer` an. Wir übergeben dem `Timer` unsere `CustomListData`, damit er auf unsere Datenquelle zugreifen kann.

{% highlight csharp %}
private Timer? _timer;

protected override void SetupOverride(CustomListData data)
{
    this.Log.Info("Initializing...");
    _timer = new Timer(new TimerCallback(OnTimer), data, 0, 1000);
    /* OnTimer = the callback that runs every time the timer triggers.
     * data    = an object that represents our data source.
     * 0       = the amount of delay before the timer starts, in milliseconds (0 means start immediately).
     * 1000    = how often to trigger the timer, in milliseconds (1000 means trigger the timer every second).
     */
}
{% endhighlight %}

### Den `Timer` aufräumen

Als Nächstes implementieren wir `CleanupOverride()`. Diese Funktion läuft beim Herunterfahren der Peakboard-Anwendung, und hier geben wir unseren `Timer` frei.

{% highlight csharp %}
protected override void CleanupOverride(CustomListData data)
{
    this.Log.Info("Cleaning up....");
    _timer?.Dispose();
}
{% endhighlight %}

### Den Callback implementieren

Im letzten Schritt implementieren wir die Callback-Funktion für den `Timer`. Sie läuft jedes Mal, wenn unser `Timer` auslöst (also einmal pro Sekunde). So funktioniert unser Callback:
1. Das Argument `state` wird wieder in ein `CustomListData`-Objekt umgewandelt, damit wir auf unsere Datenquelle zugreifen können. (Wir haben unser `CustomListData`-Objekt ja an den Konstruktor des `Timer` übergeben. Daher kommt dieses `state`-Argument.)
1. Ein `CustomListObjectElement` wird erzeugt, das eine einzelne Zeile in der Ausgabe der Datenquelle darstellt.
1. Eine zufällige Nachricht aus dem Parameter `MyMessages` wird ausgewählt und dem `CustomListObjectElement` hinzugefügt.
1. Dem `CustomListObjectElement` wird ein Zeitstempel hinzugefügt.
1. Das `CustomListObjectElement` wird in die Ausgabe der Datenquelle geschoben. (Wir verwenden `Update()`, um eine vorhandene Ausgabe zu ersetzen. Soll das `CustomListObjectElement` stattdessen an die vorhandenen Daten angehängt werden, kommt `Add()` zum Einsatz.)

{% highlight csharp %}
private void OnTimer(object? state)
{
    this.Log.Info("event triggered...");

    if (state is CustomListData data)
    {
        // The row of data we're creating.
        var item = new CustomListObjectElement();

        // Add the timestamp.
        item.Add("TimeStamp", DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss"));

        // Add a random message from the `MyMessages` parameter.
        var MyMessages = data.Properties["MyMessages"].Split('\n');
        var random = new Random();
        item.Add("Message", MyMessages[random.Next(MyMessages.Length)]);

        // Replace the data source's output with our row of data.
        this.Data.Push(data.ListName).Update(0, item);
    }
}
{% endhighlight %}

## Ergebnis

So sieht unsere Datenquelle in Aktion aus, wenn sie an ein Tabellen-Control gebunden ist:

![Peakboard-Tabelle, gebunden an eine eigene Push-Extension-Datenquelle, zeigt eingehende Zeilen mit TimeStamp und Message an](/assets/2026-02-15/result.gif)

Dass wir keine tatsächliche Quelle haben, ist natürlich nicht realistisch. Unsere Demo zeigt aber alle grundlegenden Schritte zum Anlegen einer ereignisgesteuerten Datenquelle. Und [der Code der Demo](https://github.com/HowToDismantle/howtodismantle.github.io/tree/main/assets/2026-02-15/PushExtension/) eignet sich als Vorlage für eigene ereignisgesteuerte Datenquellen.

Als Anregung hier ein Beispiel, wie eine realistische ereignisgesteuerte Datenquelle aussehen könnte:
1. In der Setup-Phase öffnen wir eine TCP-Verbindung zu einer Maschine.
1. Jedes Mal, wenn eine TCP-Nachricht eintrifft, verarbeiten wir sie und rufen `Data.Push` auf.
1. In der Cleanup-Phase schließen wir die TCP-Verbindung.
