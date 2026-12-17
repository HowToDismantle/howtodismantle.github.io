---
title: "Peakboard-Anwendungen mit Apache Guacamole im Browser zeigen"
description: "Apache Guacamole macht aus einer RDP-Sitzung einen HTML5-Stream. Wir betreiben Peakboard BYOD auf einer Azure-VM und zeigen das Dashboard in jedem Browser."
date: 2026-06-01 00:00:00 +0200
en_url: /administration/apache-guacamole/
tags: administration
image: /assets/2026-06-01/title.png
image_header: /assets/2026-06-01/title.png
bg_alternative: true
read_more_links:
  - name: Guck mal, Mama, ohne GUI! Peakboard-Installationen über die Kommandozeile automatisieren
    url: /de/administration/installation-kommandozeile/
  - name: Seite an Seite - Peakboard BYOD friedlich neben anderen Windows-Anwendungen betreiben
    url: /de/administration/byod/windows-apps/
  - name: Apache-Guacamole-Projekt (Englisch)
    url: https://guacamole.apache.org/
downloads:
  - name: guacamole-setup.sh
    url: /assets/2026-06-01/guacamole-setup.sh
  - name: index.html
    url: /assets/2026-06-01/index.html
redirect_from:
  - /de/Ach-du-gruene-Guacamole-Peakboard-Anwendungen-fit-fuers-Web-machen.html
permalink: /de/administration/apache-guacamole/
---
Apache Guacamole ist ein clientloses Remote-Desktop-Gateway, das eine RDP-Sitzung in einen HTML5-Stream verwandelt, sodass ein Peakboard-Dashboard auf einem Windows-Rechner in jedem Webbrowser zu sehen ist, ohne etwas zu installieren. In diesem Artikel richten wir Guacamole mit Docker Compose und Nginx auf einer Linux-VM in Azure ein, verbinden es mit einer Windows-VM mit BYOD-Runtime und bauen eine Startseite, die das Dashboard direkt öffnet. Wie Peakboard-Anwendungen nativ im Browser laufen, zeigt [Peakboard LINK](/de/peakboard-hub/peakboard-link/).

Eine Frage taucht erstaunlich oft auf: Lässt sich ein Peakboard-Dashboard in einem Webbrowser anzeigen, ohne auf dem Rechner des Betrachters irgendetwas zu installieren? Die Antwort lautet ja, und die Geheimzutat heißt Apache Guacamole. Das ist ein clientloses Remote-Desktop-Gateway, das jede RDP-Sitzung in einen HTML5-Stream verwandelt, der im Browser läuft. Keine Plugins, keine Java-Applets, überhaupt keine Client-Software. Nur eine URL.

In diesem Artikel gehen wir das komplette Setup durch: eine Windows-VM in Azure mit der Peakboard BYOD Runtime, eine Linux-VM mit Guacamole und eine schlanke Landingpage, die Besucher automatisch direkt mit dem Live-Dashboard verbindet. Die Installation von Peakboard selbst ist im [Artikel zur Installation über die Kommandozeile](/de/administration/installation-kommandozeile/) beschrieben, deshalb konzentrieren wir uns hier auf die Guacamole-Seite.

## Die Architektur

Das Setup besteht aus zwei VMs, die innerhalb desselben virtuellen Azure-Netzwerks miteinander sprechen:

{% highlight text %}
[Browser] --> [GuacServer:80 Nginx] --> [GuacServer:8080 Guacamole] --> [PeakboardVM:3389 RDP]
{% endhighlight %}

**PeakboardVM** ist eine Windows-11-VM, auf der die Peakboard BYOD Runtime läuft. Die automatische Anmeldung ist eingerichtet, sodass der Desktop mit laufender Runtime jederzeit bereitsteht. **GuacServer** ist eine schlanke Ubuntu-VM, auf der Apache Guacamole per Docker läuft. Davor sitzt Nginx als Reverse Proxy, liefert unter der Root-URL eine gebrandete Landingpage aus und leitet die Guacamole-Anfragen im Hintergrund weiter.

Das Schöne an diesem Ansatz: Der Benutzer im Browser merkt nie, dass er eine RDP-Sitzung vor sich hat. Er sieht einfach das Dashboard.

![Das Endergebnis: Ein Peakboard-Dashboard in einem ganz normalen Browserfenster, voll interaktiv, ohne Client-Software.](/assets/2026-06-01/peakboard-dashboard-browser-guacamole-rdp-session.png)

## Den Guacamole-Server einrichten

So sieht die Ressourcengruppe im Azure-Portal mit beiden VMs und den zugehörigen Ressourcen aus:

![Azure-Ressourcengruppe in East US mit zwei virtuellen Maschinen für Peakboard und Guacamole samt Disks, NSGs, IPs und VNET](/assets/2026-06-01/azure-resource-group-peakboard-guacamole-vms.png)

Wir brauchen eine Linux-VM. Nichts Besonderes, eine Standard_B2s (2 vCPUs, 4 GB RAM) mit Ubuntu 24.04 LTS reicht völlig aus. Nachdem die VM angelegt ist, installieren wir Docker:

{% highlight bash %}
apt-get update -qq
apt-get install -y ca-certificates curl
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) \
  signed-by=/etc/apt/keyrings/docker.asc] \
  https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo ${VERSION_CODENAME}) stable" \
  | tee /etc/apt/sources.list.d/docker.list > /dev/null
apt-get update -qq
apt-get install -y docker-ce docker-ce-cli \
  containerd.io docker-compose-plugin
{% endhighlight %}

## Der Docker-Compose-Stack

Guacamole besteht aus drei Komponenten, die wir als Docker-Container betreiben: **guacd** (der Verbindungsdaemon, der RDP, VNC und SSH spricht), **guacamole** (die Java-Webanwendung) und **MySQL** (zum Speichern von Verbindungen und Benutzerkonten). Als vierten Container ergänzen wir **Nginx**, der unsere Landingpage ausliefert und als Reverse Proxy vor Guacamole sitzt.

{% highlight yaml %}
version: "3.8"
services:
  guacd:
    image: guacamole/guacd:latest
    container_name: guacd
    restart: always
    networks: [guac-net]

  mysql:
    image: mysql:8.0
    container_name: guac-mysql
    restart: always
    environment:
      MYSQL_ROOT_PASSWORD: YourRootPassword
      MYSQL_DATABASE: guacamole_db
      MYSQL_USER: guacamole_user
      MYSQL_PASSWORD: YourGuacPassword
    volumes:
      - mysql-data:/var/lib/mysql
      - ./initdb:/docker-entrypoint-initdb.d
    networks: [guac-net]

  guacamole:
    image: guacamole/guacamole:latest
    container_name: guacamole
    restart: always
    depends_on: [guacd, mysql]
    environment:
      GUACD_HOSTNAME: guacd
      MYSQL_HOSTNAME: mysql
      MYSQL_DATABASE: guacamole_db
      MYSQL_USER: guacamole_user
      MYSQL_PASSWORD: YourGuacPassword
    ports: ["8080:8080"]
    networks: [guac-net]

  nginx:
    image: nginx:alpine
    container_name: nginx
    restart: always
    ports: ["80:80"]
    volumes:
      - ./nginx/default.conf:/etc/nginx/conf.d/default.conf
      - ./html:/usr/share/nginx/html
    depends_on: [guacamole]
    networks: [guac-net]

volumes:
  mysql-data:
networks:
  guac-net:
    driver: bridge
{% endhighlight %}

## Die Datenbank initialisieren

Bevor wir den Stack hochfahren, müssen wir das Datenbankschema für Guacamole erzeugen. Das Docker-Image von Guacamole bringt dafür ein praktisches Skript mit:

{% highlight bash %}
mkdir -p initdb
docker run --rm guacamole/guacamole \
  /opt/guacamole/bin/initdb.sh --mysql > initdb/001-schema.sql
{% endhighlight %}

Damit haben wir das vollständige Schema einschließlich der Tabellen für Benutzer, Verbindungen und Berechtigungen. MySQL verarbeitet beim ersten Start jede `.sql`-Datei in `/docker-entrypoint-initdb.d`, wir müssen unsere Dateien also nur im Ordner `initdb` ablegen.

## Die RDP-Verbindung vorkonfigurieren

Jetzt wird es interessant. Statt uns bei Guacamole anzumelden und die Verbindung von Hand anzulegen, können wir sie direkt in die Initialisierung der Datenbank einbauen. Dazu legen wir eine zweite SQL-Datei an, die nach dem Schema ausgeführt wird:

{% highlight sql %}
USE guacamole_db;

INSERT INTO guacamole_connection (connection_name, protocol)
  VALUES ('Peakboard RDP', 'rdp');

SET @cid = LAST_INSERT_ID();

INSERT INTO guacamole_connection_parameter
  (connection_id, parameter_name, parameter_value) VALUES
  (@cid, 'hostname',    '10.0.0.4'),
  (@cid, 'port',        '3389'),
  (@cid, 'username',    'YourUser'),
  (@cid, 'password',    'YourPassword'),
  (@cid, 'security',    'nla'),
  (@cid, 'ignore-cert', 'true'),
  (@cid, 'width',       '1920'),
  (@cid, 'height',      '1080'),
  (@cid, 'dpi',         '96');

INSERT INTO guacamole_connection_permission
  (entity_id, connection_id, permission)
  SELECT entity_id, @cid, 'READ'
  FROM guacamole_entity WHERE name = 'guacadmin';
{% endhighlight %}

Wir verwenden die private IP (`10.0.0.4`), weil beide VMs im selben virtuellen Azure-Netzwerk liegen. Der Parameter `ignore-cert` steht auf `true`, weil wir uns mit einem selbstsignierten RDP-Zertifikat verbinden. Die Auflösung ist auf 1920x1080 eingestellt, lässt sich aber an das anpassen, was am besten zum Dashboard passt.

## Nginx einrichten

Nginx erledigt zwei Aufgaben: Er liefert unter `/` unsere Landingpage aus und leitet alles unter `/guacamole/` an die Guacamole-Webanwendung weiter. Die Header für das WebSocket-Upgrade sind hier unverzichtbar, weil Guacamole den Stream der Live-Sitzung über WebSockets überträgt:

{% highlight nginx %}
server {
    listen 80;
    server_name _;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }

    location /guacamole/ {
        proxy_pass http://guacamole:8080/guacamole/;
        proxy_buffering off;
        proxy_http_version 1.1;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $http_connection;
        proxy_set_header Host $host;
        proxy_read_timeout 86400;
    }
}
{% endhighlight %}

Der `proxy_read_timeout` von 86400 Sekunden (24 Stunden) verhindert, dass Nginx inaktive Verbindungen kappt. Ohne ihn würde die RDP-Sitzung nach dem Standard-Timeout von 60 Sekunden abbrechen.

## Die Landingpage mit automatischer Verbindung

Besucher sollen den Anmeldebildschirm von Guacamole gar nicht erst zu sehen bekommen. Stattdessen bauen wir eine HTML-Seite, die sich im Hintergrund an der Guacamole-API authentifiziert und die RDP-Sitzung sofort in einem iframe lädt, der das gesamte Browserfenster ausfüllt. Diese `index.html` kommt in den Ordner `html`, den Nginx unter der Root-URL ausliefert. Die vollständige Datei steht unten zum Download bereit.

Die Seite hat einen dunklen Header mit Statusanzeige, einen Lade-Spinner, der erscheint, solange die Verbindung aufgebaut wird, und einen iframe über das gesamte Browserfenster, in dem die RDP-Sitzung erscheint. Das JavaScript übernimmt den kompletten Authentifizierungsablauf: Es holt sich ein Sitzungstoken von der Guacamole-REST-API, sucht die erste verfügbare Verbindung, baut einen Client-Identifier zusammen (einen URL-sicheren, Base64-kodierten String aus der Verbindungs-ID, dem Typ `c` für Connection und der Datenquelle `mysql`) und lädt den Guacamole-Client in den iframe. Schlägt die Verbindung fehl, versucht es die Seite alle fünf Sekunden erneut.

## Die Windows-VM vorbereiten

Für ein reibungsloses Erlebnis muss sich die Windows-VM automatisch anmelden, damit Desktop und Peakboard Runtime immer bereitstehen, wenn sich jemand verbindet. Das richten wir über die Windows-Registry ein:

{% highlight powershell %}
$regPath = "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon"
Set-ItemProperty -Path $regPath -Name "AutoAdminLogon" -Value "1"
Set-ItemProperty -Path $regPath -Name "DefaultUserName" -Value "YourUser"
Set-ItemProperty -Path $regPath -Name "DefaultPassword" -Value "YourPassword"
{% endhighlight %}

Außerdem soll die Peakboard Runtime bei der Anmeldung automatisch starten. Am saubersten geht das über einen Registry-Eintrag im Run-Schlüssel:

{% highlight powershell %}
Set-ItemProperty `
  -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run" `
  -Name "PeakboardRuntime" `
  -Value '"C:\Program Files\Peakboard\Runtime\Peakboard.Runtime.WPF.exe"'
{% endhighlight %}

Sobald die Peakboard-Management-Ports offen sind, erscheint die VM im Peakboard Designer wie jede andere Box. Wir können Anwendungen hochladen, die Runtime überwachen und alles aus der Ferne verwalten, während Guacamole unabhängig davon die Browserseite übernimmt.

![Peakboard Box Settings mit ausgewählter Azure-VM und Live-Vorschau des Andon-Dashboards Station 5 neben dem Bereich Actions](/assets/2026-06-01/peakboard-designer-remote-vm-box-settings.png)

## Firewall und Netzwerksicherheit

Auf der Azure-Seite müssen wir die richtigen Ports öffnen. Der Guacamole-Server braucht die Ports 80 und 443 (HTTP/HTTPS), öffentlich erreichbar. Die Windows-VM braucht Port 3389 (RDP), erreichbar aus dem virtuellen Netzwerk, aber nicht unbedingt aus dem öffentlichen Internet, da Guacamole sich über das private Netzwerk verbindet. Wenn wir die Runtime aus der Ferne über den Peakboard Designer verwalten wollen, sollten wir zusätzlich die Peakboard-Management-Ports (40404, 40405, 40408, 40409) öffnen.

## Starten und testen

Sobald alles an seinem Platz ist, starten wir den Stack mit einem einzigen Befehl:

{% highlight bash %}
cd /opt/guacamole
docker compose up -d
{% endhighlight %}

Nach etwa 30 Sekunden, in denen die Container initialisieren und MySQL die Init-Skripte verarbeitet, können wir prüfen, ob alles läuft:

{% highlight text %}
$ docker ps
NAMES        STATUS                 PORTS
nginx        Up 2 hours             0.0.0.0:80->80/tcp
guacamole    Up 2 hours             0.0.0.0:8080->8080/tcp
guac-mysql   Up 2 hours             3306/tcp, 33060/tcp
guacd        Up 2 hours (healthy)   4822/tcp
{% endhighlight %}

Alle vier Container sollten laufen, und `guacd` sollte als healthy gemeldet werden. Jetzt können wir einen Browser auf die öffentliche IP des Servers richten. Die Landingpage lädt, authentifiziert sich automatisch an Guacamole, und ein paar Sekunden später erscheint das Peakboard-Dashboard direkt im Browser, voll interaktiv mit Maus- und Tastaturunterstützung.

## Fazit

Am Ende haben wir ein Fenster in ein Live-Dashboard von Peakboard, das im Browser läuft und keinerlei Installation erfordert. Der Betrachter braucht kein RDP, keine Peakboard-Software und muss nicht einmal wissen, dass im Hintergrund ein Windows-Rechner steht. Er öffnet einfach eine URL und sieht das Dashboard.

Das vollständige Setup-Skript steht unten zum Download bereit. Es übernimmt die gesamte Guacamole-Installation, einschließlich Docker, Datenbank, Nginx-Proxy und Landingpage. Wir übergeben einfach RDP-Host, Benutzername und Passwort als Argumente, und schon kann es losgehen.
