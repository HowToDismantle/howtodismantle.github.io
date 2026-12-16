---
title: "Eigene SAP-Funktionsbausteine mit Integration Flows ausführen"
seo_title: "Eigene SAP-Funktionsbausteine per Integration Flow ausführen"
description: "Eigener SAP-Funktionsbaustein on premise über den Cloud Connector: Ein Integration Flow stellt ihn als JSON-Endpunkt für Peakboard zur Verfügung."
date: 2025-06-07 03:00:00 +0200
en_url: /sap/custom-function-modules/
tags: sap
image: /assets/2025-06-05/title.png
image_landscape: /assets/2025-06-05/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Das Eis ist gebrochen - Wie SAP Integration Suite und Peakboard Hub beste Freunde wurden
    url: /de/sap/sap-integration-suite/
  - name: Cloud Connector herunterladen (Englisch)
    url: https://tools.hana.ondemand.com/#cloud
downloads:
  - name: Iflow Z_PB_DELIVERY_MONITOR.zip
    url: /assets/2025-06-05/Z_PB_DELIVERY_MONITOR.zip
  - name: SAPDeliveries.pbmx
    url: /assets/2025-06-05/SAPDeliveries.pbmx
redirect_from:
  - /de/Mission-RFC-Possible-Eigene-Funktionsbausteine-mit-Integration-Flows-ausfuehren.html
permalink: /de/sap/eigene-funktionsbausteine/
---

Einen eigenen SAP-Funktionsbaustein in einem On-Premise-System ruft die SAP Integration Suite über den Cloud Connector auf, und ein Integration Flow stellt ihn als JSON-Endpunkt bereit. In diesem Artikel bauen wir einen solchen iFlow für den RFC-Funktionsbaustein `Z_PB_DELIVERY_MONITOR` und rufen ihn aus Peakboard auf.

Vor ein paar Wochen haben wir SAP BTP und die SAP Integration Suite vorgestellt und gezeigt, wie sich ein [Integration Flow mit dem Peakboard Hub verbinden](/de/sap/sap-integration-suite/) lässt.
In diesem Artikel bauen wir einen Integration Flow, der einen JSON-Endpunkt bereitstellt, den Peakboard aufrufen kann.

Dieser Integration Flow ruft einen RFC-Funktionsbaustein in SAP auf. Das SAP-System ist über einen Cloud Connector an die BTP angebunden. Dieses Setup ist typisch für Kunden, die SAP-Systeme on-prem betreiben, aber BTP und die Integration Suite nutzen möchten, um mit Nicht-SAP-Programmen (etwa einer Peakboard-Anwendung) zu kommunizieren.

## Der RFC-Funktionsbaustein

In unserem Beispiel verwenden wir einen einfachen kundeneigenen Funktionsbaustein namens `Z_PB_DELIVERY_MONITOR`. Er hat einen Importparameter, `I_VSTEL`, der für eine Versandstelle steht. Zurück kommt eine Tabelle mit den Lieferungen, die sich an dieser Versandstelle im Versandprozess befinden.

Die folgenden Screenshots zeigen einen Aufruf in der Testumgebung der Transaktion SE37. Übergeben wir die Versandstelle `I_VTEL = 1000`, liefert der Baustein 11 Lieferungen zurück, die kurz vor dem Versand stehen. Wir wollen einen Integration Flow bauen, der Folgendes tut:
1. Die Versandstelle `I_VSTEL` als Query-Parameter entgegennehmen.
2. Die Lieferungen als JSON-Tabelle zurückgeben.

![SE37-Testergebnis von Z_PB_DELIVERY_MONITOR mit I_VSTEL 1000 und 11 Einträgen in T_DELIVERIES, später aus Peakboard genutzt](/assets/2025-06-05/010.png)

![SE37-Ergebnistabelle T_DELIVERIES mit 11 Lieferungen der Shipping Point Hamburg samt Kunden, Orten, Gewichten für Peakboard](/assets/2025-06-05/020.png)

## Den Cloud Connector einrichten

Der [SAP Cloud Connector](https://tools.hana.ondemand.com/#cloud) muss auf der On-prem-Seite des SAP-Systems installiert werden. Um ihn mit dem BTP-Portal zu verbinden, gehen wir so vor:

1. Die installierte Instanz des Cloud Connectors wird über `https://localhost:8443/` konfiguriert.
2. In der Konfiguration des Cloud Connectors tragen wir den Subaccount der BTP-Instanz ein, mit der wir uns verbinden wollen. Dafür brauchen wir die ID und die Region. Beides lässt sich direkt in der BTP nachschlagen.
3. Im Untermenü des Subaccounts wählen wir **Cloud to on-premises** und legen ein neues **Mapping virtual to Internal System** an. In unserem Fall ist das System ein ABAP-System.
4. Wir tragen alle Standardattribute ein, etwa Anwendungsserver, Instanznummer und Anmeldedaten.
5. Unterhalb des Systemeintrags geben wir die Ressourcen an, auf die zugegriffen werden soll. Das ist der Name unseres Funktionsbausteins. Der folgende Screenshot zeigt den konfigurierten Subaccount, das gemappte System und die Ressource.
   ![SAP Cloud Connector, Cloud to On-Premises, RFC-Mapping auf ein ABAP-System mit Ressource Z_PB_DELIVERY_MONITOR für Peakboard](/assets/2025-06-05/030.png)
6. Im BTP-Portal wählen wir den zugehörigen Subaccount und dort den Reiter **Cloud Connectors**. Unter **Exposed Back-End Systems** ist die aktive Verbindung zu sehen.
   ![SAP BTP Cockpit, Seite Cloud Connectors, Status Connected und freigegebenes RFC-Backend-System als Available für Peakboard](/assets/2025-06-05/040.png)
7. Wir wählen **Destination** und tragen die Standardattribute wie Anwendungsserver, Instanznummer usw. ein. Später im Integration Flow verweisen wir auf den Namen dieser Destination. Der Integration Flow findet seine Verbindung über die entsprechenden Attribute und damit auch den Weg durch den Cloud Connector.
   ![SAP BTP Cockpit, Destinations, RFC-Destination myEC5 vom Proxy-Typ OnPremise mit Schaltfläche Check Connection für Peakboard](/assets/2025-06-05/050.png)
8. Mit dem Button **Check Connection** prüfen wir, ob die Verbindung funktioniert.
   ![SAP-BTP-Dialog Check Connection für Destination myEC5 bestätigt für Peakboard die Erreichbarkeit über den Cloud Connector](/assets/2025-06-05/060.png)

## Den Integration Flow bauen

Unser Integration Flow übersetzt einen eingehenden HTTP-Aufruf in einen RFC-Aufruf. Hier ein Überblick über die einzelnen Schritte:

1. Den eingehenden HTTP-Aufruf konfigurieren.
2. Das XML für den RFC-Aufruf vorbereiten.
3. Den RFC-Aufruf ausführen.
4. Die Antwort des RFC-Aufrufs von XML nach JSON übersetzen.
5. Den JSON-String an den Aufrufer zurückgeben.

Dieser Screenshot zeigt den gesamten Integration Flow:

![SAP-iFlow Z_PB_DELIVERY_MONITOR mit HTTPS-Sender, Prepare XML, Call RFC an MyEC5 und Convert to JSON für Peakboard](/assets/2025-06-05/070.png)

Sehen wir uns die einzelnen Schritte nun genauer an.

### Den eingehenden HTTP-Aufruf konfigurieren

Wir legen die Route für den externen Aufruf fest. In unserem Fall verwenden wir dafür den Namen des Funktionsbausteins.

![HTTPS-Senderverbindung des SAP-iFlows mit Adresse /Z_PB_DELIVERY_MONITOR und Benutzerrolle ESBMessaging.send für Peakboard](/assets/2025-06-05/080.png)

Wichtig ist außerdem, dass der Parameter `i_vstel` vom externen Aufrufer in einen Header innerhalb des Integration Flows weitergereicht werden darf.

![Laufzeitkonfiguration des SAP-Integration-Flows mit Profil Cloud Integration und erlaubtem Header i_vstel für Peakboard](/assets/2025-06-05/075.png)

### Das XML für den RFC-Aufruf vorbereiten

Die Payload, die den RFC-Aufruf darstellt, ist XML. Für unseren relativ einfachen Funktionsbaustein sieht das XML so aus. Der tatsächliche Wert der Versandstelle für den Parameter `I_VSTEL` wird über den Skriptausdruck `${header.i_vstel}` gefüllt, also dynamisch aus dem Header übernommen.

{% highlight xml %}
<ns1:Z_PB_DELIVERY_MONITOR xmlns:ns1="urn:sap-com:document:sap:rfc:functions">
     <I_VSTEL>${header.i_vstel}</I_VSTEL>
</ns1:Z_PB_DELIVERY_MONITOR>
{% endhighlight %}

![Content Modifier Prepare XML mit RFC-XML-Rumpf für Z_PB_DELIVERY_MONITOR, I_VSTEL kommt aus dem Header i_vstel, Peakboard](/assets/2025-06-05/090.png)

Bei komplexeren Funktionsbausteinen sind andere Schritte nötig, um [das XML aufzubauen](https://community.sap.com/t5/technology-blog-posts-by-sap/cloud-integration-creating-xml-structure-for-remote-function-call-rfc-that/ba-p/13559556).

### Den RFC-Aufruf ausführen

Wir senden den RFC-Aufruf mit einem Request-Reply-Schritt. Konfigurieren müssen wir dabei nur den Namen der Destination (siehe oben). Die Payload und der Name des aufzurufenden Funktionsbausteins sind im XML festgelegt.

![RFC-Empfängerverbindung des SAP-iFlows mit Destination myEC5 für den Schritt Call RFC hinter dem Peakboard-JSON-Endpunkt](/assets/2025-06-05/100.png)

### Die Antwort des RFC-Aufrufs übersetzen

Die Antwort des RFC-Aufrufs kommt als XML im Message Body zurück. In Peakboard lässt sich mit JSON leichter arbeiten als mit RFC. Deshalb übersetzen wir den XML-Code mit einem XML-to-JSON-Converter nach JSON.

![XML To JSON Converter im SAP-iFlow mit Doppelpunkt als Präfix-Trenner und aktivem Suppress JSON Root Element für Peakboard](/assets/2025-06-05/110.png)

## Authentifizierung

Der Aufrufer des Service muss authentifiziert sein. Am einfachsten geht das, indem wir im BTP-Portal zur Integration Runtime wechseln und dort ein Paar Service Keys erzeugen. Mit Client-ID und Client-Secret lässt sich der Aufruf dann per Basic Authentication authentifizieren.

![SAP-BTP-Serviceschlüssel MyKeys von MySAPProcessIntegrationRuntime mit unkenntlicher OAuth-Client-ID und Secret für Peakboard](/assets/2025-06-05/120.png)

## Die Peakboard-Anwendung

Im Peakboard Designer legen wir eine neue JSON-Datenquelle an. Sie ruft unseren Integration Flow mit einem Query-Parameter namens `I_VSTEL` auf. Um den richtigen Pfad zu den Tabellendaten im JSON-String auszuwählen, klicken wir auf die drei Punkte. Damit öffnet sich ein Assistent, der die Sache deutlich einfacher macht.

Bei einem komplizierteren Funktionsbaustein kann auch der Pfad zur Verarbeitung des Body komplizierter ausfallen. In unserem Fall ist die eigentliche Payload aber einfach die Tabelle der Lieferungen.

![Peakboard-JSON-Datenquelle ruft den iFlow mit I_VSTEL=1000 und Basic Auth auf, Pfad T_DELIVERIES.item, 11 Lieferungen](/assets/2025-06-05/130.png)

## Ergebnis

Zur Darstellung der Daten verwenden wir ein Tabellen-Control mit etwas schicker Formatierung. Dieser Screenshot zeigt das Endergebnis der Peakboard-Anwendung:

![Peakboard-Tabelle Shipping Point Hamburg Deliveries mit Datum, Lieferung, Kunde, PLZ, Ort und Gewicht aus dem SAP-iFlow](/assets/2025-06-05/140.png)
