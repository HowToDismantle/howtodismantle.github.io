---
title: "Jahresrückblick 2026 - Das Jahr, in dem die Box verschwand"
description: "Unser Jahresrückblick 2026: 48 Artikel zu Peakboard LINK, Vibe Coding, SAP, Hardware und UI sowie die Releases 4.2, 4.3, 4.4 und Hub 2.3 im Überblick."
date: 2023-03-01 00:00:00 +0000
en_url: /basics/year-in-review/2026/
tags: basics
image: /assets/2026-12-21/title.jpg
image_header: /assets/2026-12-21/title.jpg
read_more_links:
  - name: Jahresrückblick 2025
    url: /de/grundlagen/jahresrueckblick/2025/
  - name: Jahresrückblick 2024
    url: /de/grundlagen/jahresrueckblick/2024/
  - name: Alle Peakboard-Releases
    url: /de/administration/releases/
faq:
  - q: "Welche Peakboard-Versionen sind 2026 erschienen?"
    a: "Wir haben 2026 über drei Versionen von Peakboard berichtet: 4.2 im Februar, 4.3 im Juni und 4.4 im September. Im November folgte Peakboard Hub 2.3."
  - q: "Was war 2026 die größte Neuerung bei Peakboard?"
    a: "Für uns war es Peakboard LINK. Eine Anwendung braucht keine Peakboard Box und keinen Windows-Rechner am Bildschirm mehr. Sie läuft auf dem Hub-Server und lässt sich in jedem Browser anzeigen und bedienen."
  - q: "Was gibt es seit 2026 Neues zu KI in Peakboard?"
    a: "Seit Peakboard 4.3 erzeugt Peakbot ganze Anwendungen aus einer Beschreibung in normaler Sprache. Seit Hub 2.3 bietet Peakboard Hub außerdem einen MCP-Server, über den ein KI-Assistent Boxen, Listen und Variablen sehen kann."
permalink: /de/grundlagen/jahresrueckblick/2026/
---
2026 haben wir in diesem Blog 48 Artikel veröffentlicht, und in diesem Jahresrückblick schauen wir auf alle zurück: Peakboard LINK und den Hub, Vibe Coding und KI, SAP, Hardware und OPC UA, UI-Design, Microsoft 365 und die drei Releases 4.2, 4.3 und 4.4. Der vorige Rückblick ist [2025](/de/grundlagen/jahresrueckblick/2025/).

**Kurz gefasst**

* Peakboard-Anwendungen laufen mit Peakboard LINK jetzt im Browser, ganz ohne Box am Bildschirm.
* KI kam gleich doppelt: als Vibe Coding im Designer und als MCP-Server im Hub.
* SAP war das Thema des Herbstes, mit sechs Artikeln zu Kanban, Dokumenten, Zeiteinträgen und Fehlteilen.
* Den ganzen Blog gibt es jetzt auch auf Deutsch.

Liebe Leserinnen und Leser in aller Welt: Die letzte Schicht des Jahres 2026 ist fast geschafft. Seit Jahren geht es in diesem Blog darum, eine Box zu zerlegen. Und dann war die Box im Oktober plötzlich weg. Die Anwendung lief trotzdem weiter. Also holen wir uns ein heißes Getränk und schauen, wie es dazu kam und was wir in diesem Jahr sonst noch alles aufgeschraubt haben.

## Die Releases auf einen Blick

Vier Releases haben in diesem Jahr den Takt vorgegeben. Zu jedem gibt es einen eigenen Artikel:

| Release | Unser Artikel | Highlights |
|---|---|---|
| [Peakboard 4.2](/de/administration/releases/peakboard-4-2/) | Februar | Parametrisierte Dataflows, verschachtelte Styled Lists, Kameraintegration, OPC-UA-Funktionen |
| [Peakboard 4.3](/de/administration/releases/peakboard-4-3/) | Juni | Vibe Coding, eigene Komponenten, Tabs im Code-Editor, Base64-Bilder |
| [Peakboard 4.4](/de/administration/releases/peakboard-4-4/) | September | Projekte als Tabs, STEP-Control für 3D-CAD-Modelle, Data Debugger für entfernte Boxen |
| [Peakboard Hub 2.3](/de/peakboard-hub/hub-2-3/) | November | Peakboard LINK, Abschied vom IIS, MCP-Server |

## Die Box verschwindet

Müssten wir einen einzigen Artikel für 2026 auswählen, wäre es der [erste Überblick zu Peakboard LINK](/de/peakboard-hub/peakboard-link/). Die Anwendung läuft auf dem Hub-Server, und als Bildschirm taugt alles, was einen Browser hat. Bemerkenswert ist, wie wenig dafür zu tun ist: Dieselbe pbmx-Datei läuft auf einer Box, auf BYOD oder als LINK, ohne dass wir ein einziges Skript anfassen.

Das Lustige daran: Einen Umweg hatten wir längst gebaut. Im Juni haben wir ein Dashboard [mit Apache Guacamole in den Browser gebracht](/de/administration/apache-guacamole/), mit zwei virtuellen Maschinen in Azure und einer ordentlichen Portion Docker. Vier Monate später genügte dafür ein Menüeintrag im Hub. So kann es gehen.

Auch sonst war im Hub viel los:
* Mit der [Hub API v2](/de/peakboard-hub/hub-api/v2/) haben wir Schnappschüsse einer laufenden Box erstellt und Dateien in den Hub und wieder heraus bewegt.
* Mit [Azure Event Hubs](/de/peakboard-hub/hub-flows/azure-event-hub/) hat ein Hub Flow Ereignisse veröffentlicht, die eine Peakboard-Anwendung wieder eingesammelt hat.
* Mit dem [Hierarchie-Control](/de/peakboard-hub/hub-dateien/hierarchie-control/) wurden aus verschachtelten Hub-Ordnern durchsuchbare Sicherheitsunterweisungen.

## KI bekommt einen Job in der Fertigung

In früheren Jahren hieß KI in diesem Blog oft, eine API aus einem Skript heraus aufzurufen. 2026 ist sie in die Werkzeuge selbst eingezogen:
* Im [Industrial Vibe Coding Tutorial](/de/ki/industrial-vibe-coding-tutorial/) haben wir ein Selbstbedienungsterminal für eine Cafeteria in normaler Sprache beschrieben, und Peakbot hat es gebaut.
* In [Vibe Coding für die Fertigung](/de/ki/vibe-coding-fertigung/) ging es darum, warum eine beliebige KI-Web-App neben einer Maschine nicht ausreicht.
* In [Peakboard Hub per MCP mit KI-Assistenten verbinden](/de/peakboard-hub/hub-api/mcp/) haben wir einem Assistenten über das Model Context Protocol (MCP) die Schleusentore geöffnet. Widerspruch gab es keinen.

## SAP, das Staffelfinale

Kein Jahr ohne SAP! Diesmal kam es spät und dafür geballt. Ab September ging es in sechs Artikeln tief in Prozesse, die jedes Werk mit SAP kennt:
* [SAP-Kanban](/de/sap/sap-kanban/): Ein Tipp auf der Box, und der Behälter wechselt zwischen voll und leer.
* [SAP-DMS-Dokumente](/de/sap/sap-dms/) und der [Upload ins DMS](/de/sap/sap-dms-upload/): Zeichnungen kommen heraus, Prüffotos gehen hinein.
* [SAP-CATS-Zeiten erfassen](/de/sap/sap-cats/) und [wieder auslesen](/de/sap/sap-cats-auslesen/): ein Terminal für Arbeitszeiten, in beide Richtungen.
* [Die Fehlteilliste](/de/sap/fehlteilliste/): Für die CO24 gibt es kein BAPI, also haben wir den Umweg über Xtract Universal.iQ genommen.

## Kameras, Waagen und jede Menge Register

Ordentlicher sind unsere Schreibtische in diesem Jahr nicht geworden. Klare Gewinner waren die Kameras:
* Mit der [Kameraintegration](/de/hardware/kameras/kamera-einbinden/) landet jede Kamera, die Windows erkennt, im Video-Control.
* Die [Axis Q3556](/de/hardware/kameras/axis-q3556/) erkennt Personen und Fahrzeuge direkt auf dem Gerät.
* Die [GVision-360°-Kamera](/de/hardware/kameras/gvision-360-kamera/) sieht den ganzen Raum, auch das Chaos hinter ihr.

Dazu kamen die Geräte, die zählen, wiegen und messen:
* Wir haben [CAS-PDN-Waagen](/de/hardware/cas-pdn/) auf das Dashboard gebracht.
* Unsere I/O-Serie ging mit dem [ADAM-6051](/de/hardware/io-module/adam-6051/) und dem [Synergy Logic SLM-MX](/de/hardware/io-module/synergy-logic-slm-mx/) weiter.
* Über [LoRaWAN und The Things Network](/de/hardware/lorawan-the-things-network/) haben wir einen Sensor über Kilometer hinweg empfangen.
* Auf dem [Handheld SCORPION 6X V2](/de/hardware/scorpion-6x-handheld/) haben wir eine Anwendung auf sechs Zoll untergebracht.

Bei Maschinen mit OPC UA sind wir endlich über einfache Werte hinausgekommen: Wir haben [OPC-UA-Methoden](/de/opc-ua/opc-ua-methoden/) aufgerufen und [komplexe Datentypen](/de/opc-ua/opc-ua-datentypen/) zerlegt.

## Schönere, schlauere Bildschirme

Gute Daten verdienen einen guten Bildschirm. Sieben Artikel haben sich ganz der Oberfläche gewidmet:
* [Die Zeichenfläche](/de/ui-design/zeichenflaeche/) sammelt Unterschriften mit Finger oder Stift ein.
* [Automatische Screenshots](/de/ui-design/screenshots-automatisieren/) machen aus einem Diagramm ein PNG und verschicken es.
* [Verschachtelte Styled Lists](/de/ui-design/verschachtelte-listen/) packen eine Liste in eine Liste, gespeist aus einem parametrisierten Dataflow.
* [Eigene Komponenten](/de/ui-design/eigene-komponenten/) beenden die Zeit, in der dieselbe Kachel zehnmal korrigiert werden musste.
* [Suchformulare](/de/ui-design/suchformulare/) helfen, wenn die Tabelle länger ist als der Bildschirm.
* [STEP-Dateien](/de/ui-design/step-dateien-werkerassistenz/) bringen das 3D-Modell an die Montagelinie.
* [Das Karten-Control](/de/ui-design/karten-control/) hat uns nach Chicago geführt, um den Zügen der Blue Line live zuzusehen.

## Microsoft 365 und Freunde

Büro und Fertigung sind wieder ein Stück zusammengerückt:
* Wir haben [Dataverse](/de/microsoft-365/dataverse/dataverse-extension/) und [Business Central](/de/microsoft-365/business-central/) angebunden.
* Aus [Microsoft Planner](/de/microsoft-365/graph-api/microsoft-planner/) wurde ein Kanban-Board.
* Der [Office-365-Kalender](/de/microsoft-365/kalender/office-365-kalender/) kam an die Linie, dargestellt mit dem [Kalender-Control](/de/microsoft-365/kalender/kalender-control/).
* Und wenn nachts etwas schiefgeht, weckt [SIGNL4](/de/datenintegration/benachrichtigungen/signl4/) die richtige Person.

## Für die Nerds

Zum Schluss die Artikel für alle, die gern unter die Haube schauen. Wir wissen, wer wir sind:
* Die Serie zu Extensions ging weiter, mit [Funktionen](/de/entwicklung/extensions/funktionen/) und [ereignisgesteuerten Datenquellen](/de/entwicklung/extensions/ereignisgesteuerte-datenquellen/).
* [Debugging mit Logdateien](/de/administration/logdateien-debugging/) zeigt, was eine Anwendung wirklich tut.
* [Zeit zwischen Ereignissen](/de/entwicklung/zeit-zwischen-ereignissen/) berechnet mit einem einzigen Dataflow-Schritt, wie lange eine Maschine stand.
* [Die Installation über die Kommandozeile](/de/administration/installation-kommandozeile/) kommt ganz ohne Klicks aus.
* [BYOD neben anderen Windows-Apps](/de/administration/byod/windows-apps/) bringt Peakboard bei, sich den Desktop zu teilen.
* [Datensouveränität](/de/administration/datensouveraenitaet/) zerlegt einen Begriff, den alle benutzen und kaum jemand erklärt.

## Auch der Blog wurde umgebaut

In diesem Jahr haben wir nicht nur Hardware zerlegt, sondern auch unseren eigenen Blog. Seit Dezember gibt es jeden Artikel auch auf Deutsch, und alle Artikel sind nach Themen sortiert statt in einer langen Liste. Alte Links funktionieren weiterhin.

## Bis nächstes Jahr

Wie immer endet das Jahr mit einem kleinen Gedicht:

*Kein Kasten am Bildschirm, kein Kabel, kein Licht,*  
*der Browser zeigt alles, die Box braucht es nicht.*  
*Die Kanbans sind voll und die Stunden gebucht,*  
*das Fehlteil gefunden, wir haben's gesucht.*  
*Die Schicht ist zu Ende, die Flows dürfen ruhn:*  
*Frohe Weihnacht, und nächstes Jahr gibt's viel zu tun!*

Ein großes Dankeschön an alle, die gelesen, gefragt, kommentiert und unsere Tippfehler gefunden haben. Im Januar geht es weiter, mit einem sehr kleinen Computer.

Alles Liebe, Michelle

![Lächelnde Person im Band-T-Shirt hält eine Peakboard Box neben Weihnachtsbaum und Geschenken, Jahresrückblick 2026](/assets/2026-12-21/title.jpg)
