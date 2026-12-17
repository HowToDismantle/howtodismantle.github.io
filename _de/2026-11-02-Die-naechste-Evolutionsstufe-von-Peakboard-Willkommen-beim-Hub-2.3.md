---
title: "Peakboard Hub 2.3 im Überblick"
description: "Peakboard Hub 2.3 bringt Peakboard LINK für Apps im Browser und verzichtet auf IIS als Grundlage. Wir zeigen beide Änderungen und viele kleinere Verbesserungen."
date: 2026-11-02 00:00:00 +0100
en_url: /peakboard-hub/hub-2-3/
tags: peakboardhub administration
image: /assets/2026-11-02/title.png
image_header: /assets/2026-11-02/title.png
bg_alternative: true
read_more_links:
  - name: Offizielle Versionshistorie des Hub (Englisch)
    url: https://help.peakboard.com/hub/Peakboard_Hub_on_premise/en-hub_version-history.html
  - name: Migration des Hub von IIS auf einen Windows-Dienst (Englisch)
    url: https://help.peakboard.com/hub/Peakboard_Hub_on_premise/en-hub_migration-iis-to-windows-service.html
  - name: Blick durchs Schlüsselloch - Peakboard LINK kennenlernen
    url: /de/peakboard-hub/peakboard-link/
  - name: Von v1 auf v2 - Die Peakboard Hub API bekommt ein Upgrade
    url: /de/peakboard-hub/hub-api/v2/
  - name: Artikel rund um den Peakboard Hub
    url: /de/peakboard-hub/
redirect_from:
  - /de/Die-naechste-Evolutionsstufe-von-Peakboard-Willkommen-beim-Hub-2.3.html
permalink: /de/peakboard-hub/hub-2-3/
---
Peakboard Hub 2.3 bringt zwei große Änderungen: [Peakboard LINK](/de/peakboard-hub/peakboard-link/), das Peakboard-Anwendungen im Browser ausführt, und eine neue Grundlage, die kein IIS mehr braucht. In diesem Artikel sehen wir uns beide an, dazu kleinere Verbesserungen wie Listenvalidierung, eine überarbeitete Dateiverwaltung, eine bessere Variablenseite und Importe im Hintergrund.

Hin und wieder kommt ein Release, bei dem es weniger um die Liste neuer Buttons geht als darum, wohin sich ein Produkt entwickelt. [Peakboard Hub 2.3](https://help.peakboard.com/hub/Peakboard_Hub_on_premise/en-hub_version-history.html) ist so eines. An der Oberfläche bringt es den üblichen Stapel an Verbesserungen: Listen, die ihre Zellen gegen eine andere Liste validieren können, einen überarbeiteten Dateimanager, eine Variablenseite, die sich endlich wie eine richtige Tabelle verhält, Importe im Hintergrund, die die Oberfläche nicht mehr blockieren, und einen Hub, der weiterläuft und sich von selbst erholt, wenn die Datenbank kurz verschwindet. Alles willkommen, nichts davon revolutionär.

Die beiden Änderungen, auf die es ankommt, sind anderer Art. Die eine bringt eine völlig neue Art, Peakboard-Anwendungen zu betreiben, und die andere baut still und leise das Fundament neu, auf dem der Hub steht. Sehen wir uns beide an.

## Peakboard LINK

Bisher brauchte eine Peakboard-Anwendung Hardware, auf der sie leben konnte: eine Peakboard Box neben dem Bildschirm oder eine BYOD-Instanz auf einem Windows-Rechner. Peakboard LINK hebt diese Voraussetzung auf. Die Anwendung läuft auf dem Hub-Server selbst, und jeder mit einem Browser verbindet sich über einen Board-Link mit ihr. Und zwar nicht als passive Ansicht; die Anwendung ist voll interaktiv, genau so, wie sie es auf einem Touchscreen vor einer Box wäre.

Jede pbmx-Datei im Dateispeicher des Hub lässt sich in eine LINK-Instanz verwandeln, und wir können mehrere Instanzen derselben Anwendung anlegen, jede mit eigenem Board-Link und eigenem QR-Code. Die Übersicht zeigt auf einen Blick, wie viele Clients mit jeder Instanz verbunden sind, und ein optionaler fünfstelliger Zugangscode verhindert, dass ein Board von jedem geöffnet wird, der zufällig die URL hat.

![Peakboard-LINK-Seite im Hub mit zwei Boards, laufenden Instanzen, QR-Codes, View-Links und 8 von 10 Gerätelizenzen](/assets/2026-11-02/peakboard-hub-link-overview.png)

Die Lizenzierung folgt derselben Idee: LINK-Geräte- und Benutzerlizenzen werden direkt im Hub zugewiesen, und die Kopfzeile zeigt, wie viele noch frei sind. Und weil der Hub weiß, aus welcher Datei eine Instanz stammt, bemerkt er, wenn eine neuere Version dieser pbmx hochgeladen wird, und bietet an, das laufende Board zu aktualisieren.

Wir haben LINK letzte Woche in [Blick durchs Schlüsselloch - Peakboard LINK kennenlernen](/de/peakboard-hub/peakboard-link/) ausführlich auseinandergenommen, vom Ablegen der Anwendung im Hub bis zum Verteilen des Links. Die Lektüre lohnt sich, denn das Bemerkenswerteste ist das, was fehlt: Es gibt keine spezielle Web-Variante einer Peakboard-Anwendung. Dieselbe pbmx läuft auf einer Box, auf BYOD oder im Browser, ohne dass ein einziges Skript oder eine einzige Datenquelle angefasst werden muss.

## Auf Wiedersehen, IIS

Die zweite große Änderung sieht niemand in der Oberfläche, und jeder, der den Hub schon einmal installiert hat, wird sie zu schätzen wissen. Der Peakboard Hub und die Peakboard Hub API laufen nicht mehr als Sites innerhalb des IIS. Sie sind jetzt eigenständige Windows-Dienste namens `PeakboardHub` und `PeakboardHubApi`, die automatisch starten und sich nach einem Fehler selbst neu starten. Der IIS wird schlicht nicht mehr gebraucht.

Wer schon einmal einen Hub auf einem Kundenserver eingerichtet hat, weiß, warum das wichtig ist. IIS bedeutete ein Windows-Feature, das installiert werden musste, einen Anwendungspool, der konfiguriert werden wollte, Bindungen, die stimmen mussten, und einen Zertifikatsspeicher, den man verstehen musste, und das alles, bevor der Hub überhaupt etwas Nützliches getan hatte. Es bedeutete außerdem, dass sich der Hub einen Webserver mit allem teilte, was sonst noch auf dieser Maschine lebte, eine wunderbare Quelle rätselhafter Portkonflikte.

Die gute Nachricht: Die Migration ist kein Projekt. Läuft das neue Setup auf einem Server mit einer IIS-Installation, stoppt es die alte Site, übernimmt die Bindungen, die wir auswählen, einschließlich der HTTPS-Zertifikate, legt die Dienste an und startet sie, öffnet die Firewall-Ports und entfernt anschließend die IIS-Site samt Anwendungspool. Die Datenbankverbindung und die übrigen Einstellungen aus der `appsettings.json` werden automatisch übernommen, und das Setup sichert die Datenbank, bevor es loslegt.

Zusammen mit den Diensten kommt der neue **Peakboard Hub Configurator** im Startmenü, und er ist die zentrale Stelle für alles Administrative rund um die beiden Dienste. Die Seite Services zeigt den aktuellen Zustand beider Dienste, alle paar Sekunden aktualisiert, mit Buttons zum Starten, Stoppen und Neustarten und einem Hinweis, dass das Stoppen des Hub auch jeden laufenden Hub Flow stoppt. Die Bereiche daneben decken die Web-Endpunkte, die Datenbankverbindung und die Authentifizierungseinstellungen ab, dazu einen Rohdaten-Editor für den seltenen Fall, dass etwas von Hand korrigiert werden muss.

![Peakboard Hub Configurator 2.3.2.0 auf der Seite Services, die Windows-Dienste Hub und Hub API laufen beide (Running)](/assets/2026-11-02/peakboard-hub-configurator-windows-services.png)

Mit anderen Worten: Ports, Zertifikate, die Datenbankverbindung und Single Sign-on werden alle hier geändert, statt die `appsettings.json` zu bearbeiten und mit dem IIS-Manager zu jonglieren. Genau so ein Werkzeug hätte es von Anfang an geben sollen.

Ein paar Dinge sollten wir wissen, bevor wir ein Produktivsystem migrieren. Windows Single Sign-on wird nicht übernommen, weil es eine Einstellung der IIS-Site war, die die Migration löscht; es wird im Configurator wieder eingeschaltet. Zertifikate müssen im persönlichen Speicher des lokalen Computers liegen, da Zertifikate aus dem IIS Central Certificate Store nicht übernommen werden können. Ports, die mit einer anderen IIS-Site geteilt werden, bleiben beim IIS. Und die automatische Sicherung umfasst nur die Datenbank; für den Dateispeicher, den Ordner der Hub Flows und die `appsettings.json` sind wir selbst verantwortlich. Der [Migrationsleitfaden](https://help.peakboard.com/hub/Peakboard_Hub_on_premise/en-hub_migration-iis-to-windows-service.html) geht all das durch, einschließlich des Wegs zurück, und ist Pflichtlektüre vor dem Wartungsfenster.

Das Setup hat bei der Gelegenheit gleich eine Generalüberholung bekommen: eine klarere Struktur, die Möglichkeit, einen entfernten SQL Server mit SQL-Authentifizierung zu verwenden, die Fähigkeit, eine bestehende leere Datenbank zu initialisieren, die automatische Erkennung und Installation der benötigten .NET-Runtime sowie neue Standardordner unter `C:\Program Files\Peakboard\PeakboardHub` und `C:\ProgramData\Peakboard\PeakboardHub`.

## Das Upgrade lohnt sich

Alles in allem ist 2.3 das folgenreichste Hub-Release seit Langem. LINK verändert, was eine Peakboard-Anwendung braucht, um zu laufen, und der Abschied vom IIS verändert, was ein Hub-Server braucht, um zu existieren. Die vollständige Liste der Änderungen steht in der [offiziellen Versionshistorie](https://help.peakboard.com/hub/Peakboard_Hub_on_premise/en-hub_version-history.html), und sie ist deutlich länger als dieser Artikel.
