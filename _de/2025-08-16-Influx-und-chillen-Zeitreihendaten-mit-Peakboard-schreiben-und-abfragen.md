---
title: "InfluxDB-Tutorial für Zeitreihendaten mit Peakboard"
description: "InfluxDB-Tutorial: Wir starten InfluxDB in Docker, schreiben Zeitreihendaten aus einer Peakboard-Anwendung und lesen sie für ein Diagramm wieder aus."
date: 2025-08-16 05:00:00 +0300
en_url: /data-integration/bi/influxdb-tutorial/
tags: api bi
image: /assets/2025-08-16/title.png
image_header: /assets/2025-08-16/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Docker-Image von InfluxDB (Englisch)
    url: https://hub.docker.com/_/influxdb
  - name: API von InfluxDB (Englisch)
    url: https://docs.influxdata.com/influxdb/v2/api/v2/
  - name: Abfragen in InfluxDB (Englisch)
    url: https://docs.influxdata.com/influxdb/v2/query-data/execute-queries/influx-api/
downloads:
  - name: MyInflux.pbmx
    url: /assets/2025-08-16/MyInflux.pbmx
redirect_from:
  - /de/Influx-und-chillen-Zeitreihendaten-mit-Peakboard-schreiben-und-abfragen.html
permalink: /de/datenintegration/bi/influxdb-tutorial/
---
InfluxDB ist eine Zeitreihendatenbank für Daten mit Zeitstempel wie Sensorwerte, und Peakboard schreibt und liest sie über ihre HTTP-API. In diesem Tutorial starten wir InfluxDB mit dem offiziellen Docker-Image, schreiben Datenpunkte aus einer Peakboard-Anwendung und lesen sie wieder aus, um sie in einem Diagramm zu zeigen. Weitere Datenbanken liegen in unserem Ordner [BI und Datenbanken](/de/datenintegration/bi/).

InfluxDB ist eine Zeitreihendatenbank. Anders als Allzweckdatenbanken wie MySQL ist InfluxDB speziell für Daten mit Zeitstempel gebaut - und sie skaliert auch bei großen Datenmengen. Entwickelt wurde sie von InfluxData, einem Unternehmen aus der Bay Area.

In diesem Artikel zeigen wir, wie wir eine Peakboard-Anwendung bauen, die aus einer InfluxDB-Datenbank liest und in sie schreibt.

## InfluxDB einrichten

### Einen InfluxDB-Container erstellen

Am einfachsten gelingt der Einstieg in InfluxDB mit dem offiziellen [Docker-Image von InfluxDB](https://hub.docker.com/_/influxdb). Der folgende Befehl startet in weniger als einer Minute einen Container und speichert seine Daten dauerhaft in einem Docker-Volume.

{% highlight text %}
docker run -d 
  --name influxdb 
  -p 8086:8086 
  -v influxdb_data:/var/lib/influxdb2 
  -e DOCKER_INFLUXDB_INIT_MODE=setup 
  -e DOCKER_INFLUXDB_INIT_USERNAME=admin 
  -e DOCKER_INFLUXDB_INIT_PASSWORD=supersecret 
  influxdb:2
{% endhighlight %}

Sobald der Container läuft, lauscht InfluxDB auf Port 8086.

### Die Datenbank einrichten

Zum Einrichten der Datenbank rufen wir `http://localhost:8086/` im Webbrowser auf.
Dort [legen wir eine Organisation an](https://docs.influxdata.com/influxdb/v2/admin/organizations/create-org/).

Danach erstellen wir einen Bucket, in dem die Daten gespeichert werden:

![InfluxDB-Seite Load Data im Reiter Buckets mit dem Button Create Bucket und dem neuen DismantleBucket für die Peakboard-Daten](/assets/2025-08-16/010.png)

Als Nächstes klicken wir auf den Reiter *API TOKENS* und [erzeugen ein neues API-Token](https://docs.influxdata.com/influxdb/v2/admin/tokens/create-token/) für Lese- und Schreibzugriffe von außen.

![InfluxDB-Seite Load Data im Reiter API Tokens mit dem Button Generate API Token und dem Token MyToken für die Peakboard-App](/assets/2025-08-16/020.png)

Jetzt können wir Daten in unsere InfluxDB-Datenbank schreiben.

## Daten schreiben

InfluxDB stellt für Lese- und Schreibzugriffe eine HTTP-API bereit. Zum Einfügen von Daten verwenden wir den [Endpunkt `api/v2/write`](https://docs.influxdata.com/influxdb/v2/write-data/developer-tools/api/):
```
POST /api/v2/write?org=LosPollosHermanos&bucket=DismantleBucket&precision=s
```

Die Query-Parameter sagen InfluxDB, wo unsere Daten abgelegt werden sollen:

| Parameter | Beschreibung |
| --------- | ----------- |
| `org`     | Die Organisation, in der die Daten gespeichert werden.
| `bucket`  | Der Bucket, in dem die Daten gespeichert werden.
| `precision` | Die Genauigkeit des Zeitstempels (`s` steht für Sekunden).

Der Request-Body enthält die Daten, die wir speichern wollen. Er verwendet das [Line Protocol von InfluxDB](https://docs.influxdata.com/influxdb/v2/reference/syntax/line-protocol/).

Hier ein Beispiel für einen Request-Body im Line Protocol:

{% highlight text %}
temperature,sensor=lab value=26.3
{% endhighlight %}

* Das Measurement ist `temperature`.
* Der Sensor heißt `lab`.
* Der Temperaturwert ist `26.3`.

In unserer Peakboard-Anwendung gibt der Anwender den Temperaturwert ein, der gespeichert werden soll:

![Peakboard-Designer-Board Influx Test Board mit dem Textfeld Temperature Value mit Wert 26.3 und dem Button Write to Influx](/assets/2025-08-16/030.png)

Hier die Building Blocks hinter dem Absenden-Button:
![Peakboard-Building-Blocks-Skript sendet Line Protocol per POST an localhost:8086/api/v2/write mit Authorization-Token-Header](/assets/2025-08-16/040.png)

Im Request-Body verwenden wir einen Platzhalter, den wir durch den tatsächlichen Wert des Anwenders ersetzen. Außerdem fügen wir zwei Header hinzu:
- `Content-Type` mit dem Wert `text/plain`
- `Authorization` mit dem Wert `Token <YourInfluxAPIToken>`

Nach dem Absenden des Requests sehen wir den übermittelten Wert im Influx Data Explorer:

![InfluxDB Data Explorer filtert DismantleBucket nach temperature, value und lab und zeigt den Peakboard-Wert 26.3](/assets/2025-08-16/050.png)

## Daten abfragen

Für Abfragen verwenden wir den [Endpunkt `api/v2/query`](https://docs.influxdata.com/influxdb/v2/query-data/execute-queries/influx-api/#send-a-flux-query-request). Die Daten kommen allerdings im CSV-Format mit mehreren Kopfzeilen zurück und müssten aufwendig geparst werden. Um uns diesen Aufwand zu sparen, verwenden wir die [InfluxDB-Extension](https://templates.peakboard.com/extensions/InfluxDB/index), die das Parsen für uns übernimmt.

Wir installieren die InfluxDB-Extension und legen anschließend eine neue Datenquelle vom Typ `InfluxDbQueryCustomList` an. Dabei geben wir folgende Parameter an:

| Parameter   | Beschreibung |
| ----------- | ----------- |
| `URL`       | Die URL des Query-API-Aufrufs, einschließlich des Organisationsnamens. Zum Beispiel: `http://localhost:8086/api/v2/query?org=LosPollosHermanos`
| `Token`     | Das API-Token, mit dem wir uns authentifizieren.
| `FluxQuery` | Der Abfragestring, der festlegt, welche Daten wir haben wollen.

Das ist unsere Beispielabfrage:

{% highlight text %}
from(bucket: "DismantleBucket")
  |> range(start: -2h)
  |> filter(fn: (r) => r._measurement == "temperature")
  |> filter(fn: (r) => r._field == "value")
  |> max()
{% endhighlight %}

Sie macht Folgendes:
1. Aus `DismantleBucket` lesen.
1. Den Zeitraum auf die letzten zwei Stunden begrenzen.
1. Auf das Measurement `temperature` filtern.
1. Auf das Feld `value` filtern.
1. Den Maximalwert in diesem Zeitfenster zurückgeben.

Der folgende Screenshot zeigt die Antwort auf unsere Abfrage. Es gibt zwei Zeitstempel für Beginn und Ende des Abfragezeitraums, und der eigentliche Wert steht in der Spalte `_value`. Unser Beispiel liefert eine einzige Zeile - weitere Felder oder Sensoren würden mehrere Zeilen erzeugen.

![Peakboard-Datenquelle InfluxDbQueryCustomList MyInfluxQuery mit URL, Token und FluxQuery und _value 26.3 in der Vorschau](/assets/2025-08-16/060.png)

## Ergebnis

Wir haben gesehen, wie einfach es ist, mit Peakboard in InfluxDB zu schreiben und daraus zu lesen. InfluxDB skaliert auf enorme Datenmengen und ist einfach zu benutzen, eignet sich aber vor allem für zeitbasierte Messwerte. Daten ohne Zeitstempel sind in anderen Datenbanktypen besser aufgehoben.
