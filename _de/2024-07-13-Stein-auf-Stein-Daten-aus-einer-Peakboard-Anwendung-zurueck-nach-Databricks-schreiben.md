---
title: "Daten aus Peakboard nach Databricks zurückschreiben"
description: "Sensordaten aus Peakboard in eine Databricks-Tabelle schreiben: Wir schicken ein INSERT per einfachem HTTP-Aufruf an den REST-Endpunkt, ganz ohne Extension."
date: 2024-07-13 12:00:00 +0200
en_url: /data-integration/bi/databricks-write-back/
tags: bi
image: /assets/2024-07-13/title.png
read_more_links:
  - name: Stein auf Stein - Databricks und Peakboard verbinden
    url: /de/datenintegration/bi/databricks/
  - name: Databricks-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Databricks/en
  - name: Dokumentation der Databricks-API / REST (Englisch)
    url: https://docs.databricks.com/api/workspace/statementexecution/executestatement
downloads:
  - name: DatabricksDataInsert.pbmx
    url: /assets/2024-07-13/DatabricksDataInsert.pbmx
redirect_from:
  - /de/Stein-auf-Stein-Daten-aus-einer-Peakboard-Anwendung-zurueck-nach-Databricks-schreiben.html
permalink: /de/datenintegration/bi/databricks-zurueckschreiben/
---
Peakboard schreibt Daten in eine Databricks-Tabelle, indem es mit seinen eingebauten HTTP-Funktionen eine `INSERT`-Anweisung an den REST-Endpunkt von Databricks schickt, ganz ohne Extension. In diesem Artikel bereiten wir die Tabelle vor, bauen den Aufruf und schreiben ein Skript, das Sensordaten an Databricks übergibt. Das Lesen zeigt der [erste Teil](/de/datenintegration/bi/databricks/).

Vor einiger Zeit haben wir gezeigt, wie wir [Daten aus Databricks abfragen](/de/datenintegration/bi/databricks/). Damals haben wir die Databricks-Extension verwendet, um einen RESTful-HTTP-Endpunkt aufzurufen und auszuwerten, über den wir ein `SELECT`-Statement an die Datenbank geschickt haben.

In diesem Artikel lernen wir, wie wir Daten in eine Databricks-Tabelle einfügen. Für diesen Befehl verwenden wir denselben Endpunkt. Diesmal brauchen wir aber keine Extension, sondern nutzen einfach die eingebaute Funktion zum Aufruf von HTTP-Endpunkten.

In unserem Beispiel schreiben wir Sensordaten in die Databricks-Tabelle.

## Die Databricks-Seite

Zuerst brauchen wir ein Access Token für den Aufruf. Wie das geht, erklären wir im [ersten Databricks-Artikel](/de/datenintegration/bi/databricks/).

Außerdem brauchen wir eine Tabelle, in der die Daten gespeichert werden. Hier ist der SQL-Befehl zum Anlegen der Tabelle:

{% highlight sql %}
CREATE TABLE sensor_data (
  timestamp DATE,
  sensorid INT,
  temperature DECIMAL(5, 2),
  humidity DECIMAL(5, 2)
);
{% endhighlight %}

Und so sieht die leere Tabelle aus, nachdem wir sie in der Databricks Workbench angelegt haben:

![Databricks-SQL-Editor mit leerer Tabelle sensor_data und den Spalten timestamp, sensorid, temperature, humidity für Peakboard](/assets/2024-07-13/010.png)

## Der Aufruf

Der Aufruf, der die Daten in die Tabelle einfügt, sieht so aus:

{% highlight sql %}
INSERT INTO sensor_data (timestamp, sensorid, temperature, humidity) 
VALUES ('2023-01-01', 1, -2.35, 76.29);
{% endhighlight %}

Wir wollen ihn aber dynamischer gestalten. Deshalb verwenden wir statt fester Werte Platzhalter der Form `#[XXX]#`:

{% highlight sql %}
INSERT INTO sensor_data (timestamp, sensorid, temperature, humidity) 
VALUES (getdate(), #[sensorid]#, #[temperature]#, #[humidity]#);
{% endhighlight %}

Aus dem ersten Artikel wissen wir, dass der SQL-Befehl in einen JSON-Aufruf verpackt werden muss, damit er an den Endpunkt geschickt werden kann:

{% highlight json %}
{
  "warehouse_id": "fcf3504ab6b8eb3b",
  "statement": "INSERT INTO sensor_data (timestamp, sensorid, temperature, humidity) VALUES (getdate(), #[sensorid]#, #[temperature]#, #[humidity]#);"
}
{% endhighlight %}

## Das Skript bauen

Den Aufruf erstellen wir mit Building Blocks. Das eigentliche Projekt ist recht einfach (es steht [hier](/assets/2024-07-13/DatabricksDataInsert.pbmx) zum Download bereit). Wir beginnen mit einem Block für die dynamische Platzhalter-Ersetzung und tragen den String ein, den wir vorhin vorbereitet haben.

Das Skript erzeugt für jeden Platzhalter einen Anschluss, an den die dynamischen Werte angedockt werden können. In unserem Beispiel ersetzen wir die Platzhalter natürlich trotzdem mit festen Werten. Das dient nur dazu, zu zeigen, wie dynamische Platzhalter funktionieren.

![Peakboard-Block zum Ersetzen von Platzhaltern mit warehouse_id und INSERT, setzt sensorid 4, temperature 5.1, humidity 80.9](/assets/2024-07-13/020.png)

In Teil 1 schicken wir den JSON-String an den HTTP-Endpunkt. Dazu geben wir die URL des Endpunkts und das Access Token an.

In Teil 2 verarbeiten wir die HTTP-Antwort mit einem JPath. Die tatsächliche Antwort von Databricks enthält eine Menge Informationen über den Aufruf und mögliche Fehler. War der Aufruf erfolgreich, steht im Pfad `status.state` der Wert `SUCCEEDED`.

![Peakboard-Building-Blocks-Skript sendet das INSERT-JSON mit Bearer-Token an Databricks und loggt den Pfad status.state](/assets/2024-07-13/030.png)

## Ergebnis

Hier ist das Endergebnis. Rechts im Log sehen wir die JSON-Antwort von Databricks sowie den String `status.state` mit dem Wert `SUCCEEDED`.

Eine gute Übung wäre es, den Fehlerfall umzusetzen. Angenommen, der String `status.state` lautet `FAILED`. Dann können wir mit derselben JPath-Methode wie zuvor die Fehlermeldung aus dem JSON-String auslesen. Wie das geht, zeigt dieser Artikel darüber, [wie JPath in Peakboard-Skripten verwendet wird](/de/entwicklung/lua/jpath/).

![Peakboard-App mit dem Button Insert Sensor Data und einem Log mit der JSON-Antwort von Databricks und dem Status SUCCEEDED](/assets/2024-07-13/040.png)

Und schließlich finden wir die eingefügten Daten in der Databricks-Tabelle. Geschafft!

![Databricks-Abfrage auf sensor_data zeigt die von Peakboard eingefügte Zeile mit Datum 2024-03-30, sensorid 4, 5.1 und 80.9](/assets/2024-07-13/050.png)
