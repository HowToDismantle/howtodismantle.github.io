---
title: "SAP OData erklärt und als Datenquelle in Peakboard genutzt"
description: "SAP OData stellt SAP-Daten als REST-Service bereit. Wir veröffentlichen einen Baustein über SEGW, lesen ihn in Peakboard und zeigen, wann OData sinnvoll ist."
date: 2024-05-18 12:00:00 +0200
en_url: /sap/sap-odata/
tags: sap
image: /assets/2024-05-18/title.png
read_more_links:
  - name: Einen RFC-basierten CRUD-OData-Service bauen (Englisch)
    url: https://www.techippo.com/search/label/OData%20Service?&max-results=8
  - name: Einen einfachen OData-Service in SAP anlegen (Englisch)
    url: https://community.sap.com/t5/technology-blogs-by-members/introduction-to-odata-and-how-to-implement-them-in-abap/ba-p/13474383
  - name: Artikel rund um SAP
    url: https://how-to-dismantle-a-peakboard-box.com/de/sap/
  - name: Den perfekten RFC-Funktionsbaustein für Peakboard bauen
    url: /de/sap/rfc-funktionsbaustein/
downloads:
  - name: SAPOdata.pbmx
    url: /assets/2024-05-18/SAPOdata.pbmx
redirect_from:
  - /de/Neue-Wege-zu-SAP-Wie-OData-in-der-SAP-Seifenoper-den-Tag-rettet.html
faq:
  - q: Was ist OData in SAP?
    a: "OData (Open Data Protocol) ist ein offener, REST-basierter Standard zum Lesen und Ändern von Daten über HTTP. In SAP veröffentlicht das SAP Gateway OData-Services, die SAP-Daten als Entity Sets in JSON oder XML bereitstellen; modelliert werden sie in der Transaktion SEGW, und sie stecken auch hinter SAP-Fiori-Apps."
  - q: Was ist der Unterschied zwischen OData und RFC?
    a: "RFC ist das eigene Protokoll von SAP, um Funktionsbausteine direkt aufzurufen, und braucht auf dem Client eine RFC-Bibliothek, während OData ein offener REST-Standard über HTTP ist, den jeder HTTP-Client nutzen kann. RFC braucht für vorhandene Funktionsbausteine keine zusätzliche Einrichtung und ist meist schneller; OData braucht einen in SEGW gebauten Service, passt aber zu Web, Cloud und Firewall-Regeln, die nur HTTPS erlauben."
  - q: Wie testet man einen SAP-OData-Service?
    a: "SAP-OData-Services werden im SAP Gateway Client getestet, der sich aus der Transaktion /IWFND/MAINT_SERVICE oder direkt mit /IWFND/GW_CLIENT öffnet. Dort lassen sich GET- und andere Requests an jedes Entity Set schicken, auch mit Filtern, und die Antwort erscheint als XML oder JSON."
permalink: /de/sap/sap-odata/
---

SAP OData ist ein REST-basiertes Protokoll, über das ein SAP-Gateway-Service SAP-Daten als JSON oder XML per HTTP bereitstellt, als Alternative zum RFC-Protokoll hinter der eingebauten SAP-Datenquelle von Peakboard. In diesem Artikel veröffentlichen wir den Funktionsbaustein `Z_PB_DELIVERY_MONITOR` in der Transaktion `SEGW` als OData-Service, lesen ihn in Peakboard aus und erklären, warum RFC in den meisten Fällen die bessere Wahl bleibt.

Auf diesem Blog haben wir schon viel darüber geschrieben, wie sich [Peakboard und SAP](/de/sap/) verbinden lassen. Dabei haben wir immer die eingebaute SAP-Integration von Peakboard genutzt, die auf dem RFC-Protokoll von SAP basiert. In mehr als 95 % aller Fälle ist das die beste Wahl für eine perfekte, reibungslose und schnelle SAP-Anbindung.

Es gibt aber Situationen, in denen es sinnvoll ist, OData statt RFC zu verwenden. Zum Beispiel, wenn OData der Unternehmensstandard ist und externe Systeme keine direkte SAP-Verbindung aufbauen dürfen.

Dieser Artikel zeigt, wie wir per OData eine Verbindung zu SAP herstellen. Aber noch einmal: OData sollte RFC nur dann vorgezogen werden, wenn es sehr gute und unausweichliche Gründe dafür gibt. Im Allgemeinen ist OData langsamer und deutlich aufwendiger einzurichten als RFC.

## OData und RFC im Vergleich

Beide Protokolle erreichen dieselben SAP-Daten, unterscheiden sich aber in fast jeder praktischen Hinsicht:

| | RFC | OData |
|---|---|---|
| Standard | Eigenes Protokoll von SAP | Offener REST-Standard (OASIS) über HTTP |
| Datenformat | ABAP-Parameter und -Tabellen | JSON oder XML |
| Client | Braucht eine RFC-Bibliothek, etwa die in Peakboard eingebaute | Jeder HTTP-Client |
| SAP-Seite | Jeder RFC-fähige Funktionsbaustein, ohne zusätzliche Einrichtung | Ein in `SEGW` modellierter und in `/IWFND/MAINT_SERVICE` registrierter Service |
| Netzwerk | SAP-Gateway-Ports, meist im Firmennetz | HTTPS, leicht durch Firewalls und in die Cloud zu führen |
| Leistung | Schnell, wenig Overhead | Langsamer, mehr Overhead pro Aufruf |
| Typischer Einsatz | Systemintegration, Anwendungen in der Fertigung | SAP Fiori, Web- und Cloud-Anwendungen |

Für Peakboard bleibt RFC über die eingebaute SAP-Datenquelle die erste Wahl. OData lohnt sich, wenn Unternehmensregeln nur HTTP-Zugriffe auf SAP erlauben.

## Die SAP-Seite konfigurieren

Wie OData-Services von Grund auf gebaut werden, erklären andere Tutorials sehr gut, deshalb gehen wir hier nicht näher darauf ein. Stattdessen verweisen wir auf eines dieser Tutorials:

* [Einen einfachen OData-Service bauen, der eine Tabelle bereitstellt](https://community.sap.com/t5/technology-blogs-by-members/introduction-to-odata-and-how-to-implement-them-in-abap/ba-p/13474383) (Englisch)
* [Einen CRUD-OData-Service auf Basis von Funktionsbausteinen bauen](https://www.techippo.com/search/label/OData%20Service?&max-results=8) (Englisch)

Der OData-Endpunkt von SAP wird hauptsächlich in der Transaktion `SEGW` konfiguriert. Ein Service besteht aus einer oder mehreren OData-Entitäten. Hinter jeder Entität steckt eine Art Funktion, die die Entität mit Leben füllt.

Der folgende Screenshot zeigt zwei Entitäten unseres Beispiel-Services.
* Die eine stellt die Tabelle `SFLIGHT` bereit.
* Die andere basiert auf der RFC-Funktion `Z_PB_DELIVERY_MONITOR`, die die Tabelle `T_DELIVERIES` enthält.

Die internen Details von `Z_PB_DELIVERY_MONITOR` haben wir in [Den perfekten RFC-Funktionsbaustein für Peakboard bauen](/de/sap/rfc-funktionsbaustein/) besprochen.

Unten links sind die Operationen zu sehen, die auf ein Entity Set angewendet werden können. Zum Abfragen von Daten (unser Hauptzweck) ist das die Operation `GetEntitySet`.

![SAP Gateway Service Builder SEGW mit Service ZPBMM, Entitätstypen SFLIGHT und TDeliveries samt SFLIGHT-Feldern für Peakboard](/assets/2024-05-18/010.png)

Per Rechtsklick auf die Service-Implementierung `SLFIGHT GetEntitySet` (**Go to ABAP workbench**) springen wir direkt in die ABAP Workbench. Der folgende Screenshot zeigt den eigentlichen ABAP-Code, der bei jeder Abfrage des Entity Sets aufgerufen wird und es mit einem Datenbank-`SELECT` füllen muss:

![SAP Class Builder ZCL_ZPBMM_DPC_EXT mit Methode SFLIGHTSET_GET_ENTITYSET, die sflight für den Peakboard-OData-Aufruf liest](/assets/2024-05-18/020.png)

Das zweite Beispiel funktioniert etwas anders. Hier gibt es ein Mapping auf einen bestehenden Funktionsbaustein namens `Z_DELIVERY_MONITOR`. Der folgende Screenshot zeigt das Mapping der Ausgabetabelle `T_DELIVERIES`. Übergibt der Aufrufer der Entität einen Filter auf das Attribut `VSTEL` (die Versandstelle), wird dieser an den Eingabeparameter `I_VSTEL` des Funktionsbausteins weitergereicht.

![SEGW-Mapping von GetEntitySet für TDeliveriesSet auf Z_PB_DELIVERY_MONITOR mit I_VSTEL und T_DELIVERIES-Feldern für Peakboard](/assets/2024-05-18/030.png)

Noch einmal: Dies ist kein Tutorial zum Bau dieser Services. Dafür sei auf die oben genannten Links verwiesen.

## Den OData-Service in SAP testen

SAP bietet die Möglichkeit, alle OData-Services zu testen und zu debuggen. Die Transaktion heißt `/IWFND/MAINT_SERVICE`. Der folgende Screenshot zeigt, wie wir in die Testumgebung gelangen:

![SAP Activate and Maintain Services mit Service ZPBMM_SRV und Schaltfläche SAP Gateway Client zum Testen für Peakboard](/assets/2024-05-18/040.png)

Dort lassen sich alle OData-Operationen für alle Entitäten eines Services testen, und sogar Filter und andere Zusätze ausprobieren. Der folgende Screenshot zeigt einen `GET`-Request für die Entität `SFLIGHT`. Unten rechts sind die eigentlichen Tabellendaten in der XML-Antwort des Services zu sehen.

![SAP Gateway Client mit GET-Anfrage auf ZPBMM_SRV/SFLIGHTSet, Status 200 und XML-Flugdaten vor der Nutzung in Peakboard](/assets/2024-05-18/050.png)

## Die Services in Peakboard verwenden

Die beiden Services in Peakboard zu nutzen, ist ziemlich einfach und bedarf kaum weiterer Erklärung. Sie lassen sich wie jeder andere OData-Endpunkt verwenden.

Der folgende Screenshot zeigt die Lieferungs-Entität. Wie wir oben gesehen haben, akzeptiert der Service die Versandstelle `VSTEL` als Filter. Andere Filter haben keine Wirkung, weil sie in der aktuellen Implementierung nicht verarbeitet werden.

![Peakboard-OData-Datenquelle auf ZPBMM_SRV mit Entitätsmenge TDeliveriesSet, Filter Vstel ge 1710 und Lieferungen als Vorschau](/assets/2024-05-18/060.png)

Die Entität für die Tabelle `SLFIGHT` funktioniert genauso. Hier werden allerdings gar keine Filter verarbeitet, weil es keine Implementierung für den Filter gibt (siehe den ABAP-Code oben). Der folgende Screenshot zeigt, dass der Filter ignoriert wird:

![Peakboard-OData-Datenquelle auf SFLIGHTSet mit ignoriertem Filter Carrid eq ZZ, die Vorschau zeigt weiterhin Carrier AA](/assets/2024-05-18/070.png)

## Fazit

Bevor OData statt RFC zum Einsatz kommt, sollte das sehr gründlich abgewogen werden. Einen sauberen OData-Service zu erstellen, erfordert tiefes Verständnis und viel Aufwand. Dafür braucht es sehr gute Gründe. Im Zweifel ist die klassische RFC-Methode immer die bessere Wahl.

## Weitere Artikel zu SAP

Den Funktionsbaustein hinter unserer OData-Entität erklärt [der perfekte RFC-Funktionsbaustein für Peakboard](/de/sap/rfc-funktionsbaustein/), und den Weg über SAP BTP in die Cloud zeigt unser Artikel zur [SAP Integration Suite](/de/sap/sap-integration-suite/). Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
