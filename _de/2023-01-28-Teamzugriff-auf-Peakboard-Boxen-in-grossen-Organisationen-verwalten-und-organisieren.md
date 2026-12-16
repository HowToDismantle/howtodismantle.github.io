---
title: "Teamzugriff auf Peakboard Boxen in großen Organisationen"
description: "Peakboard Boxen über viele Teams und Standorte: Wir vergleichen zwei Aufbauten: Peakboard Hub als zentraler Zugang oder Boxen in der AD-Domäne."
date: 2023-01-28 12:00:00 +0200
en_url: /administration/team-access/
tags: administration bestpractice
image: /assets/2023-01-28/title.png
read_more_links:
  - name: Offizielle Dokumentation zu Peakboard Hub (Englisch)
    url: https://help.peakboard.com/hub/en-hub_connectpbdesigner.html
  - name: Sehenswertes Video auf YouTube
    url: https://www.youtube.com/watch?v=E-aYuWoDiEM&ab_channel=Peakboard
redirect_from:
  - /de/Teamzugriff-auf-Peakboard-Boxen-in-grossen-Organisationen-verwalten-und-organisieren.html
permalink: /de/administration/teamzugriff/
---
In einer großen Organisation sollen Content-Teams ihre Peakboard Boxen erreichen, ohne je Box-Zugangsdaten zu erhalten, und das gelingt entweder über einen zentralen Peakboard Hub, der Zugriffe pro Benutzergruppe vergibt, oder indem die Boxen in die Active-Directory-Domäne des Unternehmens aufgenommen werden. In diesem Artikel vergleichen wir beide Aufbauten am Beispiel einer IT-Abteilung und zweier Content-Teams in Frankreich und China. Weitere Artikel liegen in unserem Ordner [Administration](/de/administration/).

Wie lassen sich Peakboard Boxen in einer großen Organisation verwalten und organisieren, über verschiedene Teams von Content-Erstellern, technischen Administratoren und Standorten hinweg? Die Zugangsdaten der Boxen an alle Beteiligten zu verschicken, ist natürlich keine Option. Dieser Artikel erklärt einige grundlegende Konzepte für den Einsatz von Peakboard Boxen in einer großen Organisation.

Nehmen wir an, es gibt eine IT-Abteilung in einer großen Organisation.
Neben der IT-Abteilung gibt es zwei Teams, die die Inhalte der Peakboard Boxen erstellen und pflegen - eines in Frankreich und eines in China.
Es gibt zwei mögliche Lösungen: Bei der ersten Variante sind die Boxen *nicht* Teil der Active-Directory-Domäne (AD) des Unternehmens (das ist der häufigste Fall). Bei der zweiten Variante *sind* die Boxen Teil der AD-Domäne des Unternehmens.

## Ohne Active Directory

Ohne Active Directory installiert die IT-Abteilung eine einzige Peakboard-Hub-Instanz. Jede Box der Organisation ist über den Hub erreichbar und kann Updates und Health Checks erhalten.

In Peakboard Hub lassen sich Benutzergruppen anlegen, um Boxen für die Zugriffskontrolle zu bündeln. In unserem Beispiel gehören die französischen Boxen zur französischen Gruppe und die chinesischen Boxen zur chinesischen Gruppe.

Jede Gruppe hat einen Gruppenschlüssel (Group Key). Die französischen und die chinesischen Content-Ersteller können mit ihrem jeweiligen Gruppenschlüssel Inhalte auf die Boxen ihrer Gruppe hochladen. Sie haben weder die Zugangsdaten einzelner Boxen noch Zugriff auf den Schlüssel der anderen Gruppe. Die französischen Content-Ersteller können also nur die französischen Boxen pflegen, die chinesischen Content-Ersteller nur die chinesischen Boxen, und die IT-Abteilung behält trotzdem die administrative Kontrolle über alles.

So sieht eine Gruppe im Hub-Portal aus. Die Gruppe enthält eine einzige Box, und der Gruppenschlüssel ist oben rechts zu sehen.

![Peakboard-Hub-Gruppe China mit Gruppenschlüssel oben rechts und der Box pb0000pt mit Benutzer pbadmin und IP 192.168.0.66](/assets/2023-01-28/010.png)

So verbinden die Content-Ersteller ihre Designer-Instanz mit dem Hub, mit ihrem Gruppenschlüssel und der Hub-URL:

![Peakboard-Hub-Verbindungsdialog im Designer mit Typ OnPremise, Hub-URL, maskiertem Gruppenschlüssel und Synchronize-Button](/assets/2023-01-28/020.png)

Danach haben sie Zugriff auf die Boxen ihrer Gruppe:

![Peakboard Designer mit den Box-Einstellungen der Box PB0000PT in My Group, Vorschau und Aktionen wie Upload visualization](/assets/2023-01-28/030.png)

## Mit Active Directory

Mit einem Active Directory (AD) kann es, wenn alle Boxen Teil der AD-Domäne sind, AD-Gruppen namens `PeakboardAdmins` und `PeakboardUsers` geben. Jedes AD-Mitglied, das zu einer dieser Gruppen gehört, hat Zugriff auf die Boxen. Damit das chinesische Team nicht auf die französischen Boxen zugreifen kann, können die Administratoren im AD spezielle Organisationseinheiten (OUs) und Anmelde-Gruppenrichtlinienobjekte (GPOs) einrichten. Diese Variante funktioniert nur mit On-Premises- oder hybriden ADs. Reine Azure ADs werden derzeit nicht unterstützt.

## Wichtiger Hinweis

Stand erstes Halbjahr 2023 ist die zweite Variante (mit AD) noch nicht verfügbar. Sie soll aber im zweiten Halbjahr 2023 veröffentlicht werden.
