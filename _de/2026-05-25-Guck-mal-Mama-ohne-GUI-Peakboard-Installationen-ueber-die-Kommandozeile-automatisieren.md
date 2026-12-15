---
title: "Peakboard über die Kommandozeile installieren"
description: "Stille Installation von Peakboard Designer und BYOD-Runtime: Wir nutzen Kommandozeilenparameter, prüfen Exit-Codes und konfigurieren per Config-Datei vor."
date: 2026-05-25 00:00:00 +0200
en_url: /administration/command-line-install/
tags: administration
image: /assets/2026-05-25/title.png
image_header: /assets/2026-05-25/title.png
bg_alternative: true
read_more_links:
  - name: PowerShell und Remotedesktopverbindung - Wie man eine Peakboard Box wirklich zerlegt
    url: /de/administration/fernwartung/powershell-remote-desktop/
  - name: Seite an Seite - Peakboard BYOD friedlich neben anderen Windows-Anwendungen betreiben
    url: /de/administration/byod/windows-apps/
  - name: Die Logdateien schlagen zurück - Ein Nerd-Leitfaden zum Debugging in Peakboard
    url: /de/administration/logdateien-debugging/
  - name: Gute-Nacht-Geschichten - Drei Wege, eine Peakboard Box aus der Ferne herunterzufahren
    url: /de/administration/fernwartung/herunterfahren/
redirect_from:
  - /de/Guck-mal-Mama-ohne-GUI-Peakboard-Installationen-ueber-die-Kommandozeile-automatisieren.html
permalink: /de/administration/installation-kommandozeile/
---
Peakboard Designer und BYOD-Runtime sind eigenständige Installer, die Kommandozeilenparameter annehmen und sich so still und unbeaufsichtigt auf vielen Rechnern gleichzeitig installieren lassen. In diesem Artikel installieren wir beide über die Kommandozeile, prüfen Exit-Code und Logdatei und konfigurieren die Runtime mit einer Config-Datei vor. Wie eine solche Installation im Browser läuft, zeigt unser [Artikel zu Apache Guacamole](/de/administration/apache-guacamole/).

Seien wir ehrlich: Sich durch Installationsassistenten zu klicken, ist für niemanden ein Vergnügen. Einmal geht das in Ordnung, aber zehnmal auf zehn Rechnern an einem Montagmorgen? Genau da kommt die Kommandozeile zur Rettung. Sowohl der Peakboard Designer als auch die BYOD Runtime kommen als eigenständige Executables, die bereitwillig Kommandozeilenparameter für vollständig stille, unbeaufsichtigte Installationen entgegennehmen. Kein Assistent, kein Klicken, kein verschütteter Kaffee, weil die Aufmerksamkeit mitten in der Installation abschweift.

Bevor wir loslegen, bringen wir das Langweilige hinter uns. Für beide Installer brauchen wir Administratorrechte, und auf dem Zielrechner muss mindestens Windows 10 20H1 (Build 19041) laufen. Beide Setups sind eigenständige .NET-8.0-Anwendungen, wir müssen uns also nicht darum kümmern, vorher eine Laufzeitumgebung zu installieren. Und wenn wir prüfen wollen, ob alles glatt gelaufen ist: Ein Exit-Code von `0` bedeutet, dass alles in Ordnung ist. Beide Installer schreiben außerdem eine Logdatei nach `C:\ProgramData\Peakboard\LocalState\Logs\Setup`. Falls also doch etwas schiefgeht, ist das die erste Stelle, an der wir nach Hinweisen suchen.

Die Binaries lassen sich direkt hier herunterladen:
- [PeakboardSetup.exe](https://downloads.peakboard.com/download/Peakboard/master/PeakboardSetup.exe) für den Designer
- [PeakboardRuntimeSetupUI.exe](https://downloads.peakboard.com/download/Peakboard/master/PeakboardRuntimeSetupUI.exe) für die BYOD Runtime

## Den Peakboard Designer still installieren

Der Installer für den Designer heißt `PeakboardSetup.exe` und bringt einen praktischen Satz an Parametern mit, über den wir jeden Aspekt der Installation steuern können:

| Parameter | Typ | Standardwert | Beschreibung |
|---|---|---|---|
| `Silent` | Bool | `False` | Führt das Setup ohne Benutzeroberfläche aus |
| `InstallPath` | String | `C:\Program Files\Peakboard\Designer` | Installationsverzeichnis |
| `CreateStartMenuShortcuts` | Bool | `True` | Legt Verknüpfungen im Startmenü an |
| `ContinueInstallation` | Bool | `False` | Überspringt die Willkommensseite und installiert sofort |
| `Update` | Bool | `False` | Update-Modus, der auf laufende Designer- oder Runtime-Prozesse prüft |

Am schnellsten kommen wir mit einer einzigen Zeile zu einer vollständig stillen Installation mit allen Standardwerten:

{% highlight bash %}
PeakboardSetup.exe Silent=True ContinueInstallation=True
{% endhighlight %}

Wenn wir es etwas ausgefeilter wollen und in ein eigenes Verzeichnis installieren, ohne Verknüpfungen im Startmenü anzulegen, sieht das so aus:

{% highlight bash %}
PeakboardSetup.exe Silent=True InstallPath="D:\Peakboard\Designer" CreateStartMenuShortcuts=False
{% endhighlight %}

Wer in seinen Skripten lieber die Syntax mit Bindestrich verwendet, kann das ebenfalls tun:

{% highlight bash %}
PeakboardSetup.exe -Silent True -InstallPath "D:\Peakboard\Designer"
{% endhighlight %}

## Die BYOD Runtime still installieren

Der Installer für die BYOD Runtime heißt `PeakboardRuntimeSetupUI.exe`. Er hat ein paar Stellschrauben mehr als der Designer, weil die Runtime zum Beispiel wissen muss, ob sie automatisch mit Windows starten soll oder ob verschlüsselte Verbindungen erzwungen werden.

| Parameter | Typ | Standardwert | Beschreibung |
|---|---|---|---|
| `Silent` | Bool | `False` | Führt das Setup ohne Benutzeroberfläche aus |
| `InstallPath` | String | `C:\Program Files\Peakboard` | Installationsverzeichnis |
| `CreateStartMenuShortcuts` | Bool | `True` | Legt Verknüpfungen im Startmenü an |
| `AddToStartup` | Bool | `False` | Fügt die Runtime dem Windows-Autostart hinzu |
| `BlockUnencryptedConnection` | Bool | `False` | Blockiert unverschlüsselte Verbindungen zur Runtime |
| `RunOnPeakboardBox` | Bool | `False` | Konfiguriert die Runtime für den Betrieb auf einer Peakboard Box |

Die schnörkellose stille Installation sieht so aus:

{% highlight bash %}
PeakboardRuntimeSetupUI.exe Silent=True
{% endhighlight %}

In einem echten Produktionsszenario wollen wir vermutlich, dass die Runtime nach einem Neustart automatisch startet, und die Sache mit verschlüsselten Verbindungen absichern:

{% highlight bash %}
PeakboardRuntimeSetupUI.exe Silent=True InstallPath="D:\Peakboard" AddToStartup=True BlockUnencryptedConnection=True
{% endhighlight %}

Und wenn wir direkt auf einer Peakboard Box installieren, gibt es dafür ein eigenes Flag:

{% highlight bash %}
PeakboardRuntimeSetupUI.exe Silent=True RunOnPeakboardBox=True
{% endhighlight %}

## Die geheime Konfigurationsdatei

Hier noch ein nettes kleines Detail, das große Rollouts zusätzlich vereinfachen kann. Der Runtime-Installer sucht vor dem Start nach einer Konfigurationsdatei unter `C:\ProgramData\Peakboard\LocalState\Setup.config`. Das ist eine einfache Key-Value-Datei, die so aussieht:

{% highlight ini %}
InitialVersion=3.12.0.1
RunOnBox=False
InstallPath=C:\Program Files\Peakboard
RunOnPeakboardBox=False
InstallService=True
CreateStartMenuShortcuts=True
AddToStartup=False
BlockUnencryptedConnection=False
WriteToRegistry=True
ProductName=Peakboard Runtime
VersionNumber=4.2
ProductPublisher=Peakboard GmbH
{% endhighlight %}

Nach der allerersten Installation wird diese Datei automatisch angelegt und enthält die Einstellungen, die dabei verwendet wurden. Der Clou: Wir können die Datei anpassen, bevor wir den Installer auf einem anderen Rechner ausführen. Legen wir vorab eine angepasste `Setup.config` auf dem Zielrechner ab, übernimmt der Installer diese Werte als Standardwerte. Und wenn wir zusätzlich Kommandozeilenparameter übergeben, überschreiben diese, was in der Konfigurationsdatei steht. Die Rangfolge lautet also: Kommandozeile schlägt Konfigurationsdatei schlägt eingebaute Standardwerte. Damit eignet sich `Setup.config` perfekt, um unternehmensweite Standardwerte festzulegen und bei Bedarf trotzdem einzelne Rechner abweichend zu konfigurieren.

## Fazit

Das war's. Schluss mit der Assistenten-Müdigkeit. Ob wir den Designer an ein Team von Ingenieuren verteilen oder die BYOD Runtime auf einer ganzen Flotte von Shopfloor-Rechnern ausrollen, eine einzige Kommandozeile genügt. Und mit `Setup.config` in der Hinterhand können wir sogar unternehmensweite Standardwerte vorab festlegen und den Installer das Denken übernehmen lassen. Viel Spaß beim Skripten!
