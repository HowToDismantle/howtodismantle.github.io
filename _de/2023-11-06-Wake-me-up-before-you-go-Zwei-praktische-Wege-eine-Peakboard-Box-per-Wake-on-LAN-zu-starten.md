---
title: "Peakboard Box per Wake-on-LAN starten"
description: "Wake-on-LAN startet eine Peakboard Box mit einem Magic Packet über das Netzwerk. Wir senden es mit dem Tool MagicPacket und per PowerShell-Skript."
date: 2023-11-06 12:00:00 +0200
en_url: /administration/remote-management/wake-on-lan/
tags: administration
image: /assets/2023-11-06/title.png
read_more_links:
  - name: Stack Overflow zu WoL mit PowerShell (Englisch)
    url: https://stackoverflow.com/questions/72853502/how-to-send-a-wake-on-lan-magic-packet-using-powershell
  - name: Gute-Nacht-Geschichten - Drei Wege, eine Peakboard Box aus der Ferne herunterzufahren
    url: /de/administration/fernwartung/herunterfahren/
redirect_from:
  - /de/Wake-me-up-before-you-go-Zwei-praktische-Wege-eine-Peakboard-Box-per-Wake-on-LAN-zu-starten.html
permalink: /de/administration/fernwartung/wake-on-lan/
---
Wake-on-LAN (WoL) startet einen Rechner über das Netzwerk, indem ein sogenanntes Magic Packet an die MAC-Adresse seines Netzwerkadapters geschickt wird, und auch Peakboard Boxen lassen sich so hochfahren. In diesem Artikel ermitteln wir die MAC-Adresse im Designer und senden das Paket auf zwei Wegen: mit dem kostenlosen Microsoft-Tool MagicPacket und mit einem kurzen PowerShell-Skript. Das Herunterfahren zeigt unser [Artikel zum Herunterfahren aus der Ferne](/de/administration/fernwartung/herunterfahren/).

Im [Artikel](/de/administration/fernwartung/herunterfahren/) der letzten Woche haben wir gesehen, wie sich eine Peakboard Box herunterfahren lässt. In diesem Artikel geht es darum, wie wir eine Peakboard Box mit [Wake-on-LAN](https://en.wikipedia.org/wiki/Wake-on-LAN) (WoL) aus der Ferne starten. Dafür gibt es zwei verschiedene Methoden.

## MagicPacket

Die erste Methode nutzt das Tool [MagicPacket](https://apps.microsoft.com/detail/magicpacket/9WZDNCRCW1MX?hl=de-de&gl=DE). Microsoft stellt MagicPacket kostenlos zur Verfügung, um WoL-Pakete an ein Gerät zu senden. Es lässt sich problemlos zusammen mit Peakboard einsetzen.

Nach der Installation des Tools legen wir einfach einen neuen Computer an. Dafür werden nur ein Name und die MAC-Adresse des LAN-Adapters der Peakboard Box benötigt. Am einfachsten finden wir diese im Tab "Connections" des Box-Dialogs im Peakboard Designer:

![Box-Einstellungen im Peakboard Designer auf dem Reiter Connections mit der Ethernet-PhysicalAddress der Box PB0000PT](/assets/2023-11-06/005.png)

So wird das Feld für die MAC-Adresse in MagicPacket ausgefüllt:

![MagicPacket-Formular für einen Computer mit Name pb0000pt, eingetragener MAC-Adresse der Peakboard Box und Speichern-Button](/assets/2023-11-06/010.png)

Das war's schon! Jetzt genügt ein Klick auf den Button, um den Bootvorgang auszulösen und die Box zu starten:

![MagicPacket-Startseite mit dem gespeicherten Computer pb0000pt und seiner MAC-Adresse, bereit zum Aufwecken der Peakboard Box](/assets/2023-11-06/020.png)

## Powershell

Dasselbe lässt sich auch aus PowerShell heraus erledigen. Es gibt viele Möglichkeiten, das WoL-Signal zu senden. Dieses Skript ist der einfachste Weg, ganz ohne zusätzliche Scriptlets oder Funktionen. Außerdem funktioniert es mit allen möglichen Formaten von MAC-Adressen:

{% highlight powershell %}
$mac = '00:E0:4C:0C:73:9C'; 
[System.Net.NetworkInformation.NetworkInterface]::GetAllNetworkInterfaces() | Where-Object { $_.NetworkInterfaceType -ne [System.Net.NetworkInformation.NetworkInterfaceType]::Loopback -and $_.OperationalStatus -eq [System.Net.NetworkInformation.OperationalStatus]::Up } | ForEach-Object { $targetPhysicalAddressBytes = [System.Net.NetworkInformation.PhysicalAddress]::Parse(($mac.ToUpper() -replace '[^0-9A-F]','')).GetAddressBytes(); $packet = [byte[]](,0xFF * 102); 6..101 | Foreach-Object { $packet[$_] = $targetPhysicalAddressBytes[($_ % 6)] }; $client = [System.Net.Sockets.UdpClient]::new([System.Net.IPEndPoint]::new(($_.GetIPProperties().UnicastAddresses | Where-Object { $_.Address.AddressFamily -eq [System.Net.Sockets.AddressFamily]::InterNetwork })[0].Address, 0)); try { $client.Send($packet, $packet.Length,[System.Net.IPEndPoint]::new([System.Net.IPAddress]::Broadcast, 9)) | Out-Null } finally { $client.Dispose() } }
{% endhighlight %}
