---
title: "Peakboard BYOD einrichten"
description: "Peakboard BYOD führt Peakboard auf eigener Windows-Hardware aus. Wir zeigen Mindestanforderungen, Setup, Lizenzierung und die automatische Anmeldung."
date: 2023-10-19 12:00:00 +0200
en_url: /administration/byod/setup/
tags: administration bestpractice
image: /assets/2023-10-19/title.jpg
redirect_from:
  - /de/Peakboard-BYOD-Der-Einsteigerleitfaden-fuer-die-BYOD-Einrichtung.html
permalink: /de/administration/byod/einrichtung/
---
Peakboard BYOD ist die Peakboard-Runtime für vorhandene Windows-Hardware, sodass eine Peakboard-Anwendung auf einem Industrie-PC oder Tablet statt auf einer Peakboard Box läuft. In diesem Artikel prüfen wir die Mindestanforderungen an die Hardware, führen das Setup aus, lizenzieren die Instanz, fügen sie im Designer hinzu und richten die automatische Anmeldung ein. Weitere Artikel liegen in unserem Ordner [BYOD](/de/administration/byod/).

Seit Jahren ist die schwarze Box das Symbol schlechthin für Peakboard. Bis Ende 2023 bietet Peakboard aber zusätzlich eine Bring-your-own-Device-Edition (BYOD) an. In diesem Artikel sehen wir uns an, wie wir ein eigenes Gerät als eigenständige Runtime-Instanz für Peakboard BYOD einrichten.

Die Installationsdateien gibt es über diesen [Link](https://downloads.peakboard.com/download/Peakboard/master/PeakboardRuntimeSetupUI.exe).

## Mindestanforderungen

Welche Hardware mindestens nötig ist, hängt stark vom Anwendungsfall ab. Die absoluten Mindestanforderungen sind aber:
* 1-GHz-CPU mit 2 Kernen
* 4 GB RAM
* 64 GB Speicherplatz

Diese Werte sollten großzügig ausgelegt werden; sie sind das absolute Minimum, damit Peakboard BYOD überhaupt läuft. Für ein flüssiges Nutzererlebnis empfiehlt es sich, sie mindestens zu verdoppeln.

Beim Betriebssystem setzt Peakboard BYOD mindestens Folgendes voraus:

* **Windows 10** (ab Version 1607), beliebige Edition, x64 (x86/ARM wird nicht unterstützt)
* **Windows 11**, beliebige Edition, x64 (x86/ARM wird nicht unterstützt)

Auf dem Betriebssystem muss das [ASP.NET Core 3.1 Runtime (v3.1.32) - Windows Hosting Bundle](https://dotnet.microsoft.com/en-us/download/dotnet/thank-you/runtime-aspnetcore-3.1.32-windows-hosting-bundle-installer) installiert sein.


## Das Setup ausführen

Das Setup selbst ist unkompliziert und bietet die Option, die Runtime beim Systemstart zu starten. In der Regel ist genau das gewünscht:

![Setup der Peakboard Runtime auf der Seite Choose Components mit den Optionen für Startmenü-Verknüpfungen und Autostart](/assets/2023-10-19/010.png)

Das Setup bringt die normale Desktop-Runtime-Anwendung mit, dazu den Management Service und den Webserver-Dienst. Auf die einzelnen Runtime-Komponenten gehen wir in einem anderen Artikel näher ein.


## Lizenzierung und Hinzufügen der Instanz zum Designer

Zuerst stellen wir sicher, dass die Runtime-Instanz ordnungsgemäß läuft. Dann können wir die Instanz im Designer hinzufügen. Im Ausgangszustand ist das Passwort leer und der Benutzername lautet 'PeakboardAdmin'.

![Peakboard-Designer-Dialog Select Peakboard Box mit TheCube, Benutzer PeakboardAdmin, leerem Passwort und Hinweis zum Setzen](/assets/2023-10-19/050.png)

Über 'Set' vergeben wir ein neues Passwort für diese Box. Es lässt sich später natürlich problemlos ändern, und es können auch weitere Benutzer für die Box angelegt werden.

![Peakboard-Designer-Dialog Set Peakboard Box password mit maskierten Feldern New password und Confirm password, OK und Cancel](/assets/2023-10-19/055.png)

Nachdem die Box im Designer hinzugefügt wurde, ist sie noch nicht lizenziert. Deshalb erscheint der folgende Dialog, um die Lizenz einzuspielen.

Für eine Lizenz wird der Hardware-Key per E-Mail an das Peakboard-Vertriebsteam geschickt. Im Gegenzug kommen ein Lizenzschlüssel und eine Box-ID zurück. Der Lizenzschlüssel ist eine kryptische Zeichenfolge (etwa 20 bis 30 Zeichen lang), und die Box-ID sieht in der Regel aus wie `PBRXXXXX`, wobei `XXXX` eine zufällige Zahl ist.

Wer die Instanz nur testen möchte, kann diesen Schritt auch überspringen und sie unlizenziert lassen. Eine unlizenzierte Peakboard-BYOD-Instanz funktioniert ohne jede Einschränkung. Es erscheint lediglich ein Banner, das auf die fehlende Lizenz hinweist.

![Peakboard-Dialog Initialize Peakboard Box mit Hardware-Schlüssel und leeren Feldern für Peakboard Box ID und Box-Lizenz](/assets/2023-10-19/030.png)


## Automatische Anmeldung

In typischen Anwendungsfällen soll die Runtime automatisch starten, sobald das Gerät eingeschaltet wird. Der erste Schritt ist daher eine automatische Windows-Anmeldung nach dem Hochfahren. Das geschieht über einen Registry-Schlüssel.

Idealerweise gibt es auf dem Rechner ein lokales Windows-Konto, das für die automatische Anmeldung verwendet wird. Mit diesem PowerShell-Skript lässt sich der Registry-Schlüssel für die automatische Anmeldung setzen; es fragt nur Benutzername und Passwort ab.

{% highlight powershell %}
$Username = Read-Host 'Enter username for auto-logon (f.e. domain\peakboard)'
$Pass = Read-Host "Enter password for $Username"
$RegistryPath = 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon'
Set-ItemProperty $RegistryPath 'AutoAdminLogon' -Value "1" -Type String 
Set-ItemProperty $RegistryPath 'DefaultUsername' -Value "$Username" -type String 
Set-ItemProperty $RegistryPath 'DefaultPassword' -Value "$Pass" -type String
{% endhighlight %}

Damit die Runtime nach der automatischen Anmeldung von selbst startet, legen wir einfach eine Verknüpfung zu `Peakboard.Runtime.Wpf.exe` im Benutzerverzeichnis `%appdata%\Microsoft\Windows\Start Menu\Programs\Startup` ab (z. B. `C:\Users\michelle\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup`).

Das Setup erledigt das auch automatisch, wenn die entsprechende Option bei der Installation gewählt wird.

## Noch mehr Feinschliff

Die oben beschriebenen Schritte sind die wesentlichen, um Peakboard BYOD auf einem normalen Gerät zum Laufen zu bringen. Oft soll das Erlebnis aber noch runder sein und "Windows" vor den Endanwendern verborgen bleiben. Dafür bieten sich diese Schritte an:

* Einen einfarbig schwarzen Desktop-Hintergrund verwenden
* Alle Verknüpfungen vom Desktop entfernen
* Die Taskleiste ausblenden
* Ein einfarbig schwarzes Profilbild für das Konto verwenden, unter dem die Runtime-Instanz läuft
* Die Windows-Energieeinstellungen an den Anwendungsfall anpassen (meist heißt das, Bildschirm-Timeout und automatischen Energiesparmodus zu deaktivieren)