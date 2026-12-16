---
title: "ICP DAS U-7500 über OPC UA mit Peakboard verbinden"
description: "Das ICP DAS U-7560M aus der U-7500-Serie bietet sechs Eingänge und sechs Relais per OPC UA. Wir binden es direkt an Peakboard an, ohne MQTT-Broker dazwischen."
date: 2024-08-22 12:00:00 +0200
en_url: /hardware/io-modules/icp-das-u-7500/
tags: hardware mqtt opcua
image: /assets/2024-08-22/title.png
read_more_links:
  - name: I/O, los geht's - Per Anhalter durch die I/O-Geräte
    url: /de/hardware/io-module/io-module-ueberblick/
  - name: Website des ICP DAS U-7560 (Englisch)
    url: https://www.icpdas.com/en/product/U-7560M
  - name: Dokumentation der ICP-DAS-U-7000-Serie (Englisch)
    url: https://www.icpdas.com/web/product/download/iiot/ua/u-7000/document/user_manual/ua-io_user_manual_en.pdf
downloads:
  - name: ICP-DAS-U-7560-OPC-UA.pbmx
    url: /assets/2024-08-22/ICP-DAS-U-7560-OPC-UA.pbmx
redirect_from:
  - /de/I-O-los-gehts-Die-ICP-DAS-U-7500-Serie-mit-OPC-UA-entfesseln.html
permalink: /de/hardware/io-module/icp-das-u-7500/
---
Die ICP-DAS-U-7500-Serie sind I/O-Module mit eingebautem [OPC-UA](/de/opc-ua/)-Server, sodass Peakboard sich direkt verbindet und fertige Einzelwerte erhält, ohne MQTT-Broker und ohne JSON-Verarbeitung. In diesem Artikel binden wir das U-7560M mit sechs digitalen Eingängen und sechs Relaisausgängen an und besprechen die Grenze bei der Zahl der Clients, die OPC-UA-Geräte meist haben.

In einem [früheren Artikel](/de/hardware/io-module/icp-das-et-2254/) haben wir uns ein I/O-Modul des taiwanesischen Herstellers ICP DAS angesehen. Im heutigen Artikel geht es um ein weiteres I/O-Modul, diesmal aus der U-7500-Serie: den [U-7560](https://www.icpdas.com/en/product/U-7560M). Er hat 6 digitale Eingänge und 6 Relaisausgänge. Der wesentliche Unterschied: Er unterstützt OPC UA als Standardweg für die Verbindung.

Wenn wir per MQTT auf I/O-Module zugreifen, brauchen wir immer eine Art MQTT-Broker dazwischen. Bei OPC UA ist das nicht der Fall. Mit OPC UA können wir Peakboard direkt mit dem I/O-Gerät verbinden. Außerdem muss bei OPC UA kein JSON-Stream verarbeitet werden, oder was auch immer das I/O-Modul sonst per MQTT verschickt. Bei OPC UA wird immer der passende skalare Wert übertragen, und der lässt sich ohne weitere Verarbeitung verwenden.

Einen Nachteil gibt es allerdings zu bedenken: Ein OPC-UA-Gerät hat in der Regel eine natürliche Obergrenze für die Anzahl der Clients. Wenn ein Eingangsereignis an mehr als 4 oder 5 Clients verteilt werden muss, kann der OPC-UA-Host unterdimensioniert sein. Das führt zu unzuverlässigem Verhalten. In diesem Fall ist MQTT womöglich die klügere Wahl.

![ICP-DAS-I/O-Modul U-7560M mit PoE, sechs Digitaleingängen IN0 bis IN5 und sechs Relaisausgängen RL0 bis RL5 für Peakboard](/assets/2024-08-22/010.png)

## Den U-7560 konfigurieren

Wie andere Produkte von ICP DAS bringt auch der U-7560 eine Weboberfläche mit. Da wir uns auf OPC UA konzentrieren wollen, müssen wir sicherstellen, dass der OPC-UA-Zugriff aktiviert ist. Der folgende Screenshot zeigt, dass sich anonymer Login, Login per Zertifikat und Login mit Benutzer und Passwort aktivieren lassen:

![OPC-UA-Einstellungen im ICP-DAS-Webinterface UA I/O mit Port 48010, anonymem Login und Benutzer-Login für Peakboard](/assets/2024-08-22/020.png)

Im Tab **Module Setting** können wir die 6 digitalen Eingänge und 6 Relaisausgänge feinjustieren. Die OPC-UA-Beschreibung erscheint in den OPC-UA-Metadaten und macht es dem OPC-UA-Client leichter, den richtigen Ein- oder Ausgang zu finden.

![ICP DAS I/O Setting mit Digitaleingang IN0, OPC-UA-Beschreibung Light Barrier und Counter Preset 0 für Peakboard](/assets/2024-08-22/030.png)

## Die Peakboard-Datenquelle einrichten

Auf der Peakboard-Seite greifen wir über den üblichen OPC-UA-Zugriff auf das Modul zu. Wir geben die IP-Adresse ein und wählen anonyme Authentifizierung.

Auf der rechten Seite ist die Struktur der OPC-UA-Metadaten zu sehen. In unserem Fall abonnieren wir den Eingang `IN0` und den Zähler `IN0_counter`. Die Beschreibung, die wir für diesen Eingang (in der Weboberfläche) festgelegt haben, taucht hier ebenfalls auf.

In unserem Beispiel gehen wir davon aus, dass wir die Ereignisse einer Lichtschranke verarbeiten. Deshalb nutzen wir den eingebauten Zähler als einfachen Weg zu einer Zählfunktion. Einen eigenen Zähler müssen wir nicht von Grund auf implementieren.

![Peakboard-Dialog Edit OPC UA data für opc.tcp://192.168.20.81:48010, anonym, Knoten IN0 mit Beschreibung Light Barrier](/assets/2024-08-22/040.png)

Der folgende Screenshot zeigt eine Test-App, die den Zustand des Eingangskanals und den aktuellen Wert des Zählers anzeigt. Der Eingangswert hat den Datentyp Boolean.

![Peakboard-Designer-Testcockpit IPC DAS U-7560M mit Eingangskanal 0 auf False, Zähler 1127 und einem Button Reset Counter](/assets/2024-08-22/050.png)

Um den Zähler auf seinen vordefinierten Anfangswert (meist 0) zurückzusetzen, schreiben wir mit Building Blocks auf einen speziellen OPC-UA-Knoten. Das I/O-Modul bietet dafür einen Knoten namens `ns=2;s=U-7560M.IN0_CounterClear`. Wird dieser Knoten auf `true` gesetzt, wird der Zähler zurückgesetzt. Um die ID eines Knotens herauszufinden, können wir den Dialog zum Abonnieren von Knoten im Fenster der Datenquelle verwenden. Dort werden sämtliche Metadaten der OPC-UA-Knoten angezeigt.

![Peakboard-OPC-UA-Baustein write value setzt NodeID ns=2;s=U-7560M.IN0_CounterClear auf True, um den Zähler zurückzusetzen](/assets/2024-08-22/060.png)

## Den Ausgang setzen

Einen Ausgangskanal zu setzen funktioniert ähnlich wie das Zurücksetzen eines Zählers: Wir schreiben auf einen Knoten. Für Ausgang 0 verwenden wir den Knoten `ns=2;s=U-7560M.RL0`. Mit 1 schalten wir den Kanal ein, mit 0 schalten wir ihn aus.

![Peakboard-Skript des Buttons Set Output to ON schreibt 1 in den OPC-UA-Knoten ns=2;s=U-7560M.RL0 und schaltet Relaisausgang 0](/assets/2024-08-22/070.png)

## Fazit

Wie dieser Artikel zeigt, ist OPC UA im Vergleich zu MQTT unkompliziert, weil kein JSON-Parsing nötig ist. Die Daten werden typsicher verarbeitet, ohne dass wir besonderes Wissen über die Quelle brauchen. Für die Verbindung nutzen wir einfach die OPC-UA-Metadaten.
