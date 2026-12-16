---
title: "Peakboard Hub Online für Einsteiger"
description: "Peakboard Hub Online ist die SaaS-Version von Peakboard Hub. Wir starten, vergleichen sie mit dem Hub vor Ort und zeigen Boxen, Verbindungen, Listen und Alarme."
date: 2023-09-05 02:00:00 +0200
en_url: /peakboard-hub/peakboard-hub-online/
tags: peakboardhub
image: /assets/2023-09-05/title.png
read_more_links:
  - name: Peakboard Hub Online ausprobieren
    url: https://hub.peakboard.com
  - name: Produktinformationen zu Peakboard Hub (Englisch)
    url: https://peakboard.com/en/product/peakboard-hub/
  - name: Dokumentation zu Peakboard Hub On-Premises (manche Teile gelten nicht für PBHO) (Englisch)
    url: https://help.peakboard.com/hub/en-hub_connectpbdesigner.html
redirect_from:
  - /de/Peakboard-Hub-Online-Eine-Einfuehrung-fuer-absolute-Einsteiger.html
permalink: /de/peakboard-hub/peakboard-hub-online/
---
Peakboard Hub Online ist die SaaS-Version von Peakboard Hub, dem zentralen Server, der Peakboard Boxen verwaltet, gemeinsame Listen speichert und Alarme verschickt, ganz ohne eigenen Server. In diesem Artikel starten wir mit Hub Online, vergleichen es mit dem Hub im eigenen Rechenzentrum und werfen einen ersten Blick auf Boxen, Verbindungen, Listen, Alarme, Organisationen und Benutzergruppen. Alle weiteren Artikel liegen in unserem Ordner [Peakboard Hub](/de/peakboard-hub/).

Peakboard hat vor Kurzem [Peakboard Hub Online](https://hub.peakboard.com) veröffentlicht, eine SaaS-Version von Peakboard Hub. Bisher gab es Peakboard Hub nur als On-Premises-Produkt. Mit Peakboard Hub Online lässt sich jetzt frei wählen, welche Version zum Einsatz kommt.

In diesem Artikel sehen wir uns an, wie der Einstieg in Peakboard Hub Online gelingt. Danach gehen wir kurz die Funktionen von Peakboard Hub durch: Peakboard Boxen, Connections, Listen, Alerts sowie Organisationen und Benutzergruppen. Dabei handelt es sich nur um einen allgemeinen Überblick. Auf einzelne Funktionen gehen wir nicht im Detail ein.


{% comment %}
## Unterschiede zwischen On-Premises und Online

Worin unterscheiden sich die On-Premises- und die Online-Version von Peakboard Hub?

Bei der On-Premises-Version wird die Software selbst eingerichtet und verwaltet, auf der eigenen Hardware. Bei der Online-Version kümmert sich Peakboard um die gesamte Infrastruktur und Verwaltung, und der Zugriff auf die Software erfolgt online.

Ein weiterer Unterschied: Peakboard Hub Online ist in einem Peakboard-Box-Abonnement enthalten, während Peakboard Hub ein separates Abonnement erfordert.

Weitere Informationen liefert diese Übersicht von der [Peakboard-Website](https://peakboard.com/en/product/peakboard-hub/):

![Vergleichstabelle Peakboard Hub on-premise und online nach Infrastruktur, Installation, Datenlimits und Lizenzierung](/assets/2023-09-05/010.png)
{% endcomment %}


## Erste Schritte

1. Wir öffnen [hub.peakboard.com](https://hub.peakboard.com/) und melden uns an.

2. Wir holen uns unseren User Group Key.
![Boxes Overview im Peakboard Hub Online mit geöffnetem Benutzermenü, der Eintrag Show Group Key ist markiert](/assets/2023-09-05/020.png)

3. Wir öffnen den Peakboard Designer und klicken in der Menüleiste auf den Peakboard-Hub-Button. Dann setzen wir den Typ auf *Online* und geben unseren User Group Key ein. Zum Schluss klicken wir auf *Connect*.
![Peakboard Designer mit Peakboard-Hub-Dialog, Verbindungstyp Online, maskiertem Group Key und Schaltfläche Connect](/assets/2023-09-05/021.png)

4. Wir klicken auf *Synchronize*.

Jetzt ist der Peakboard Designer mit Peakboard Hub Online verbunden. Damit hat der Peakboard Designer Zugriff auf die Peakboard Boxen, Connections und Listen, die mit dem Hub verknüpft sind.

Sehen wir uns nun die Funktionen von Peakboard Hub Online an.


## Peakboard Boxen

**Peakboard Boxen** lassen sich mit Peakboard Hub Online verbinden. So können wir unsere Peakboard Boxen über Peakboard Hub Online verwalten und überwachen.

Bei einer verbundenen Peakboard Box können wir zum Beispiel die Netzwerkeinstellungen ändern, das aktuelle Dashboard ansehen, die Ressourcenauslastung überwachen und vieles mehr.

![Boxes Overview im Peakboard Hub Online mit drei Peakboard Boxen der Gruppe Office, Vorschau und Restart-Schaltfläche](/assets/2023-09-05/024.png)

Wie sich eine Box zu Peakboard Hub Online hinzufügen lässt, zeigt [dieser Artikel](/de/peakboard-hub/peakboard-hub-online-boxen/).


## Connections

In Peakboard Hub Online speichert eine **Connection** die Informationen, die für die Verbindung zu einem Datensystem nötig sind. Ein Datensystem ist zum Beispiel ein SAP-System, ein Oracle-Datenbankserver oder eine Web-Ressource. Zu den gespeicherten Informationen gehören etwa eine IP-Adresse, ein Port und, besonders wichtig, Zugangsdaten.

Mit einer Connection lassen sich die Informationen zum Datensystem automatisch ausfüllen, wenn wir im Peakboard Designer eine Datenquelle hinzufügen.

Connections machen es bequem, mehrere Datenquellen anzulegen, die auf dasselbe Datensystem zugreifen. Dank Connections müssen wir nicht jedes Mal dieselben Informationen von Hand eingeben. Noch wichtiger ist aber, dass IT-Abteilungen mit Connections Zugriff auf geschützte Datensysteme gewähren können, ohne die eigentlichen Zugangsdaten weiterzugeben.

Hier nutzen wir im Peakboard Designer eine Connection, um die Informationen für eine SAP-Datenquelle auszufüllen:

![Vorher-nachher-Ansicht einer Peakboard-SAP-Datenquelle, die wiederverwendete Verbindung EC5 füllt Server und Login](/assets/2023-09-05/022.png)


## Listen

In Peakboard Hub Online lassen sich mit **Listen** tabellarische Daten speichern und mit Peakboard Boxen teilen. Die Boxen können Änderungen auch an die Liste zurückschicken. Außerdem lässt sich eine Liste in Peakboard Hub Online von Hand bearbeiten.

Eine Peakboard Box nutzt eine Liste, indem sie eine Peakboard-Hub-List-Datenquelle hinzufügt.

Eine Peakboard Box ändert eine Liste über ein Skript, das die Liste bearbeitet.

So sieht eine Liste in Peakboard Hub Online aus:

![Peakboard-Hub-Online-Liste FridgePowerConsumption mit den Spalten TS und Power und Symbolleiste mit Save und Add](/assets/2023-09-05/025.png)

Einen ausführlicheren Blick auf Listen in Peakboard Hub Online wirft [dieser Artikel](/de/peakboard-hub/hub-listen/sensordaten/).


## Alerts

Peakboard Boxen können **Alerts** an Peakboard Hub Online senden. Ein Alert ist eine Benachrichtigung mit einem Schweregrad (`info`, `warning` oder `problem`) und einer Nachricht.

Peakboard Boxen senden Alerts per Skript. In Peakboard Hub Online lassen sich alle Alerts einsehen. Neue Alerts können auf Wunsch auch per E-Mail zugestellt werden.

![Alerts-Seite im Peakboard Hub Online mit Warning-, Problem- und Info-Meldungen neben Alert Settings für E-Mails](/assets/2023-09-05/023.png)


## Organisationen und Benutzergruppen

In Peakboard Hub Online gehören Benutzer zu **Organisationen** und **Benutzergruppen**. Eine Organisation steht für ein Unternehmen, eine Benutzergruppe für ein Team innerhalb dieses Unternehmens. Eine Organisation enthält also eine oder mehrere Benutzergruppen.

Ein Benutzer gehört zu einer oder mehreren Organisationen. Und innerhalb jeder Organisation gehört ein Benutzer genau einer Benutzergruppe an.

Nehmen wir zum Beispiel an, John Doe arbeitet bei der Acme Corporation im amerikanischen Team. Dann gehört er zur Organisation "Acme Corporation" und zur Benutzergruppe "American Team".

Benutzergruppen dienen der Zugriffssteuerung für Peakboard Boxen, Connections und Listen.

![Diagramm der Organisation Acme Corporation im Peakboard Hub mit American, French und Chinese Team als Benutzergruppen](/assets/2023-09-05/030.png)
