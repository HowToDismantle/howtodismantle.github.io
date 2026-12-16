---
title: "PowerShell und Remote Desktop auf der Peakboard Box"
description: "Admin-Aufgaben auf einer Peakboard Box: Wir schalten Remote Desktop per PowerShell frei, melden uns am Windows-System der Box an und tauschen Dateien aus."
date: 2025-04-10 02:00:00 +0200
en_url: /administration/remote-management/powershell-remote-desktop/
tags: administration
image: /assets/2025-04-10/title.png
image_header: /assets/2025-04-10/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um Organisation & Administration
    url: /de/administration/
redirect_from:
  - /de/PowerShell-und-Remotedesktopverbindung-Wie-man-eine-Peakboard-Box-wirklich-zerlegt.html
permalink: /de/administration/fernwartung/powershell-remote-desktop/
---
Eine Peakboard Box läuft mit einem abgesicherten Windows, und mit den Windows-Zugangsdaten, die mit der Box geliefert werden, können Administratoren per PowerShell Remote Desktop freischalten, etwa für Windows-Updates, Compliance-Software oder ODBC-Treiber. In diesem Artikel bereiten wir die Box mit PowerShell vor, melden uns per Remote Desktop an und tauschen Dateien mit ihr aus. Weitere Artikel liegen in unserem Ordner [Fernwartung](/de/administration/fernwartung/).

Die Peakboard Box ist so gebaut, dass sie sofort loslegt, sobald sie ausgepackt und an Strom und Netzwerk angeschlossen ist. Die Peakboard Runtime ist darauf ausgelegt, sicher auf der Hardware der Peakboard Box zu laufen. Alle nicht unbedingt nötigen Softwarekomponenten sind abgeschaltet oder in den Ruhezustand versetzt. Das verkleinert die Angriffsfläche.

Manchmal ist es trotzdem nötig, Peakboard Boxen auf administrativer Ebene zu verwalten. Das ist möglich. Die Peakboard Box läuft unter Windows, und die Zugangsdaten für das Windows-System werden bei der physischen Auslieferung der Box mitgeliefert.

Einige Aufgaben, für die administrative Rechte nötig sind:

- Windows-Updates installieren
- Zusätzliche Software installieren, um den Rechner an interne Sicherheits- und Compliance-Richtlinien anzupassen
- Zusätzliche Software für eine Anwendung installieren, die auf der Peakboard Runtime läuft (z. B. ODBC-Treiber)
- Fehlerereignisse im Ereignisprotokoll verfolgen und überwachen
- Updates der Peakboard Runtime manuell installieren
- Das Gerät in die AD-Domäne aufnehmen

Bevor wir in die technischen Details einsteigen, ist eines wichtig: Der Zugriff auf eine Peakboard Box mit administrativen Rechten ist ein Sicherheitsrisiko und kann die Stabilität des Systems beeinträchtigen. Solche Eingriffe sollten also nur dann erfolgen, wenn sie wirklich nötig sind.

Für die Verwaltung der Peakboard Box nutzen wir Remotedesktop. Vorher müssen wir die Peakboard Box aber erst für Remotedesktop vorbereiten, und das erledigen wir mit PowerShell.

## Remotedesktop mit PowerShell vorbereiten

Zuerst starten wir PowerShell als Administrator:

![Windows-Suche nach powe mit geöffnetem Kontextmenü von Windows PowerShell, Als Administrator ausführen für die Peakboard Box](/assets/2025-04-10/010.png)

Dann führen wir diese Befehle aus:

{% highlight powershell %}
net start winrm
Set-Item WSMan:\localhost\Client\TrustedHosts -Value {IP}
Enter-PSSession -ComputerName {IP} -Credential {Box Hostname}\pbadmin
{% endhighlight %}

Was dabei passiert:

1. Wir starten den Dienst `winrm`, weil wir ihn für administrative Aufgaben auf anderen Rechnern (wie unserer Peakboard Box) aus der Ferne brauchen.
2. Wir setzen die IP-Adresse unserer Peakboard Box auf die Liste der vertrauenswürdigen Hosts.
3. Wir starten eine Remote-Sitzung auf unserer Peakboard Box. Dabei werden wir nach dem Administratorpasswort gefragt.

![Admin-PowerShell mit net start winrm, Eintrag der Peakboard-Box-IP in TrustedHosts und Aufruf von Enter-PSSession](/assets/2025-04-10/020.png)

![Windows-PowerShell-Anmeldedialog für Benutzer PB7403 pbadmin mit maskiertem Passwort beim Verbinden mit der Peakboard Box](/assets/2025-04-10/025.png)

Sobald die PowerShell-Sitzung steht, führen wir diese Befehle aus:

{% highlight powershell %}
Set-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -name "fDenyTSConnections" -value 0
Enable-NetFirewallRule -DisplayGroup "Remote Desktop"
exit
exit
{% endhighlight %}

Was dabei passiert:

1. Wir ändern einen Wert in der Registry der Box, um Remotedesktopverbindungen zu erlauben. (Standardmäßig sind sie deaktiviert.)
2. Wir öffnen den Port für Remotedesktop in der Firewall.
3. Wir beenden die Remote-Sitzung und schließen die PowerShell-Konsole.

![Remote-PowerShell-Sitzung auf der Peakboard Box setzt fDenyTSConnections auf 0 und aktiviert die Firewallregel Remote Desktop](/assets/2025-04-10/030.png)

## Anmeldung per Remotedesktop

Jetzt können wir uns per Remotedesktop an der Peakboard Box anmelden. Die Schritte:

1. Remotedesktop über die Windows-Suche starten.
2. Mit der IP-Adresse und den Administrator-Zugangsdaten der Box eine Remotedesktop-Sitzung aufbauen. Nach erfolgreicher Anmeldung erscheint ein schwarzer Desktop mit einem einzigen geöffneten Terminalfenster.
3. `explorer` in das Terminal eingeben und `Enter` drücken. Daraufhin startet die gewohnte Windows-Desktopumgebung.

![Remotedesktopverbindung zur Peakboard Box unter 192.168.1.152 mit schwarzem Desktop und einem einzelnen cmd.exe-Fenster](/assets/2025-04-10/040.png)

## Dateien mit der Box austauschen

Um Dateien mit der Box auszutauschen (z. B. um einen ODBC-Treiber zu installieren), nutzen wir die folgende Freigabe:
```
\\{Boxname}\Share
```
Auf die Dateien können wir dann aus der Remotedesktop- oder der PowerShell-Sitzung heraus zugreifen.

## Fazit

Wir haben gezeigt, wie wir mit PowerShell und Remotedesktop auf eine Peakboard Box zugreifen. Dabei gilt: Unsachgemäß durchgeführt, kann das die Sicherheit und Stabilität beeinträchtigen.
