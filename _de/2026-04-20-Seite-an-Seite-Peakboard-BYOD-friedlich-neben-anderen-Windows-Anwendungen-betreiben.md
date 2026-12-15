---
title: "Peakboard BYOD neben anderen Windows-Apps betreiben"
description: "Peakboard BYOD im Fenster neben anderen Apps: Wir steuern das Runtime-Fenster, nutzen die Extension Desktop Toolbox und öffnen aus Peakboard einen Browser."
date: 2026-04-20 00:00:00 +0200
en_url: /administration/byod/windows-apps/
tags: administration
image: /assets/2026-04-20/title.png
bg_alternative: true
read_more_links:
  - name: Desktop-Toolbox-Extension (Englisch)
    url: https://templates.peakboard.com/extensions/Desktop-Toolbox/index
  - name: Desktop-Toolbox-Extension auf GitHub (Englisch)
    url: https://github.com/Peakboard/PeakboardExtensions/tree/master/DesktopToolbox
downloads:
  - name: DesktopAppSamples.pbmx
    url: /assets/2026-04-20/DesktopAppSamples.pbmx
redirect_from:
  - /de/Seite-an-Seite-Peakboard-BYOD-friedlich-neben-anderen-Windows-Anwendungen-betreiben.html
permalink: /de/administration/byod/windows-apps/
---
Peakboard BYOD läuft meist im Vollbild als einzige Anwendung, die Runtime kann aber auch in einem Fenster neben anderen Windows-Apps auf demselben Desktop laufen. In diesem Artikel starten und platzieren wir das Runtime-Fenster, steuern es mit der Extension Desktop Toolbox aus der Anwendung und öffnen aus Peakboard einen Webbrowser. Die Installation zeigt unsere [Anleitung zur Einrichtung von BYOD](/de/administration/byod/einrichtung/).

Peakboard-Anwendungen sind dafür gemacht, auf Tablets, auf einer Peakboard Box mit angeschlossenem Touchscreen oder auf anderen Industrie-PCs zu laufen. In all diesen Szenarien sind sie normalerweise die einzige Anwendung auf dem Gerät und laufen im Vollbildmodus. Der Anwender weiß oder sieht in der Regel nicht, dass im Hintergrund ein Windows-Betriebssystem arbeitet, das eigentlich mehrere Windows-Anwendungen auf einem Desktop zulässt. In diesem Artikel sehen wir uns an, wie sich eine Peakboard-Anwendung auf einem Windows-Desktop neben anderen Anwendungen nutzen lässt. Dieses Nutzungsmuster ist nicht sehr verbreitet, kann für bestimmte Anwendungsfälle aber sehr praktisch sein.

## Einrichtung

Für die Einrichtung der Runtime verwenden wir einfach eine normale BYOD-Installation, wie in [diesem Artikel](/de/administration/byod/einrichtung/) beschrieben. Die Runtime lässt sich wie jede andere Windows-Anwendung starten, indem wir `Peakboard.Runtime.WPF.exe` ausführen. Sie kann nur einmal gestartet werden. Nachdem die Runtime hochgefahren ist, zeigt sie die zuletzt aktivierte Anwendung. Wollen wir zwischen Anwendungen wechseln, genügt ein Doppelklick auf eine pbmx-Datei im Windows Explorer.

Neben der Runtime selbst gibt es zwei Windows-Dienste: den Peakboard Management Service und den Peakboard Webserver. Sie werden benötigt, um wie bei jeder anderen Peakboard-Instanz über den Designer oder den Hub auf die BYOD-Instanz zuzugreifen, sowohl lokal als auch aus der Ferne.

Brauchen wir keinerlei externe Steuerung der Anwendung über Hub oder Designer, können wir die beiden Windows-Dienste auch stoppen und die Runtime einfach als normale Windows-Programmdatei ausführen.

## Das Fenster steuern

Um das Fenster der Peakboard-Anwendung zu steuern, stehen mehrere Building Blocks zur Verfügung, mit denen sich das Fenster zwischen minimiert, Vollbild und Fenstermodus umschalten lässt.

Soll die Anwendung nicht im Vollbildmodus starten, legen wir einfach den entsprechenden Building Block in das Aktivierungsskript des Startbildschirms.

![Peakboard Building Blocks zum Umschalten des Anwendungsfensters von Vollbild in den Fenstermodus](/assets/2026-04-20/peakboard-building-blocks-switch-window-fullscreen-mode.png)

Falls wir die Peakboard-Anwendung in den Vordergrund holen müssen, gibt es auch dafür einen passenden Building Block.

![Peakboard Building Blocks mit Steuerelementen für das Anwendungsfenster wie in den Vordergrund holen, minimieren, Fenstermodus und Vollbild](/assets/2026-04-20/peakboard-building-blocks-application-window-controls.png)

## Die Desktop-Toolbox-Extension

Um mehr über die Betriebssystemumgebung des Endanwenders zu erfahren, können wir die [Desktop-Toolbox-Extension](https://templates.peakboard.com/extensions/Desktop-Toolbox/index) verwenden. Wie der Name schon sagt, bietet sie eine Reihe von Werkzeugen und Funktionen rund um den Einsatz einer Peakboard-Anwendung neben anderen Anwendungen. Die Datenquelle selbst liefert den aktuellen Windows-Benutzernamen und die Version des Betriebssystems. Weitere Funktionen kommen in Zukunft voraussichtlich hinzu.

![Konfiguration der Datenquelle der Desktop-Toolbox-Extension im Peakboard Designer mit Vorschau von Windows-Benutzername und Betriebssystemversion](/assets/2026-04-20/peakboard-desktop-toolbox-extension-data-source-configuration.png)

## Einen Browser öffnen

Um einen Browser außerhalb der Peakboard-Anwendung zu öffnen, können wir die entsprechende Custom Function der Desktop-Toolbox-Extension verwenden.

Weitere Custom Functions der Toolbox sind in der GitHub-Dokumentation der Extension beschrieben: [Desktop-Toolbox-Extension auf GitHub](https://github.com/Peakboard/PeakboardExtensions/tree/master/DesktopToolbox).

![Peakboard Building Blocks, die die Custom Function OpenURLInBrowser aufrufen, um aus der Anwendung heraus einen externen Browser zu starten](/assets/2026-04-20/peakboard-building-blocks-open-url-external-browser.png)
