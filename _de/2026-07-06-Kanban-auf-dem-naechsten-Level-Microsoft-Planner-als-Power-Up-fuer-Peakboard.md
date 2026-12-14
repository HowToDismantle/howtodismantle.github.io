---
title: "Microsoft Planner als Kanban-Ansicht in Peakboard anzeigen"
description: "Für Microsoft Planner gibt es keine eingebaute Datenquelle, daher zeigen wir Pläne, Buckets, Aufgaben und Checklisten mit der Graph-Extension als Kanban-Board."
date: 2026-07-06 00:00:00 +0200
en_url: /microsoft-365/graph-api/microsoft-planner/
tags: msgraph office365
image: /assets/2026-07-06/title.png
image_header: /assets/2026-07-06/title.png
bg_alternative: true
read_more_links:
  - name: Erste Schritte mit den neuen Office-365-Datenquellen
    url: /de/microsoft-365/office-365-datenquellen/
  - name: Mehr Schwung im Arbeitsalltag - Ein Continuous-Improvement-Board der nächsten Generation mit Office 365 To Do
    url: /de/microsoft-365/microsoft-to-do/
  - name: Artikel rund um Microsoft Graph
    url: /de/microsoft-365/graph-api/
downloads:
  - name: MSPlannerDemo.pbmx
    url: /assets/2026-07-06/MSPlannerDemo.pbmx
redirect_from:
  - /de/Kanban-auf-dem-naechsten-Level-Microsoft-Planner-als-Power-Up-fuer-Peakboard.html
permalink: /de/microsoft-365/graph-api/microsoft-planner/
---
Für Microsoft Planner gibt es in Peakboard keine eingebaute Office-365-Datenquelle, daher liest die Graph-Extension Pläne, Buckets und Aufgaben über die Microsoft Graph API und macht daraus ein Live-Kanban-Board für die Fertigung. In diesem Artikel richten wir die Entra-App ein, erklären das Objektmodell von Planner, zeigen Aufgaben mit ihren Checklisten und legen neue Aufgaben aus Peakboard an. Die Grundlagen liegen in unserem Ordner [MS Graph API](/de/microsoft-365/graph-api/).

Die Microsoft Graph API ist das zentrale Tor zu fast allem im Microsoft-365-Ökosystem. Ob Benutzer, Gruppen, Kalender, Teams-Nachrichten, SharePoint-Listen oder - wie in diesem Artikel - Microsoft Planner: Die Graph API stellt all das über eine einzige, einheitliche REST-Schnittstelle bereit. Peakboard bringt bereits eine ganze Reihe eingebauter Datenquellen für die gängigsten Microsoft-365-Szenarien mit, etwa für Kalender, Outlook, Teams, ToDo und SharePoint-Listen. Damit ist von Haus aus schon viel abgedeckt, und für viele Projekte ist das alles, was wir brauchen. Die Idee hinter der Graph-Extension ist, über diese eingebauten Konnektoren hinauszugehen und Aufgaben zu lösen, die sie schlicht nicht abdecken - und Microsoft Planner ist ein perfektes Beispiel für genau so einen Fall. In diesem Artikel sehen wir uns an, wie wir aus einer Peakboard-Anwendung über die Graph API auf Microsoft Planner zugreifen, um unsere Planner-Boards in live aktualisierte, Shopfloor-taugliche Kanban-Dashboards zu verwandeln. Ein wichtiger Hinweis vorab: Es gibt eine ältere Graph-Extension, die [hier](https://github.com/Peakboard/PeakboardExtensions/tree/master/GraphExtension) verfügbar ist, die aber nicht mehr nutzbar ist und nur mit Peakboard-Versionen unter 4.1 funktioniert. Ab Version 4.1 gibt es eine neue Graph-Extension, die wir in diesem Artikel durchgehend verwenden und die [hier](https://github.com/Peakboard/PeakboardExtensions/tree/master/MicrosoftGraph) verfügbar ist.

## Die Azure-Entra-App einrichten

Bevor wir überhaupt mit der Graph API sprechen können, brauchen wir eine App-Registrierung in Azure Entra. Das ist die Anwendungsidentität, mit der sich Peakboard gegenüber Microsoft 365 authentifiziert und die Berechtigungen anfordert, die es zum Lesen und Schreiben von Planner-Daten braucht. Die korrekte Einrichtung ist ein einmaliger Aufwand, und der gesamte Ablauf - die App registrieren, die API-Berechtigungen konfigurieren und die Administratorzustimmung erteilen - ist im [Repository der Microsoft-Graph-Extension](https://github.com/Peakboard/PeakboardExtensions/tree/master/MicrosoftGraph) ausführlich dokumentiert. Es empfiehlt sich, diese Einrichtung zuerst durchzugehen und die resultierende Client-ID, Tenant-ID und das Secret griffbereit zu halten, denn wir brauchen sie bei der Konfiguration der Datenquelle.

Der entscheidende Teil der App-Registrierung sind die API-Berechtigungen, die wir ihr erteilen. Für unser Planner-Szenario brauchen wir eine Handvoll Microsoft-Graph-Berechtigungen. `Tasks.Read.All` und `Tasks.ReadWrite.All` geben uns Lese- und Schreibzugriff auf die Planner-Aufgaben und Aufgabenlisten, und das ist der Kern dessen, was wir vorhaben. `Group.Read.All` wird benötigt, weil Planner-Pläne innerhalb von Microsoft-365-Gruppen liegen und wir diese Gruppen daher auflösen können müssen. `User.Read` und `User.Read.All` schließlich erlauben es uns, die Benutzer aufzulösen, denen Aufgaben zugewiesen sind, sodass wir auf unserem Board echte Namen statt kryptischer IDs anzeigen können. Alle Anwendungsberechtigungen erfordern die Zustimmung eines Administrators, daher müssen wir sicherstellen, dass sie als erteilt angezeigt werden, bevor es weitergeht.

![App-Registrierung in Azure Entra mit den Microsoft-Graph-API-Berechtigungen für Planner-Aufgaben, Gruppen und Benutzer, Administratorzustimmung erteilt](/assets/2026-07-06/azure-entra-app-graph-api-permissions-planner-tasks.png)

## Das Objektmodell von Planner verstehen

Bevor wir Daten abrufen, hilft es zu verstehen, wie die Planner-Objekte zueinander in Beziehung stehen. Ganz oben steht die Microsoft-365-**Gruppe** - jeder Plan gehört zu genau einer Gruppe. Ein **Plan** ist das eigentliche Kanban-Board, und innerhalb eines Plans heißen die Spalten, die wir sehen, **Buckets** (im Screenshot unten: Initiating, Planning, Executing und so weiter). Die einzelnen Karten sind die **Aufgaben** (Tasks), und jede Aufgabe ist genau einem Bucket zugeordnet. Die Hierarchie lautet also einfach Gruppe → Plan → Bucket → Aufgabe. Die Graph-Extension bildet dieses Modell direkt ab: Sie stellt für jedes dieser Objekte eine eigene Liste bereit - Gruppen, Pläne, Buckets und Aufgaben. So können wir sie einzeln abfragen und dann in Peakboard zusammenführen. Um einen bestimmten Plan anzusprechen, brauchen wir seine Plan-ID, die wir bequem direkt aus der URL ablesen können, wenn wir das Board in der Planner-Web-App öffnen.

![Microsoft-Planner-Board mit Buckets und Aufgaben, die Plan-ID in der Browser-URL hervorgehoben](/assets/2026-07-06/microsoft-planner-board-buckets-tasks-plan-id-in-url.png)

## Die Datenquelle einrichten

Mit der Plan-ID in der Hand können wir jetzt die eigentlichen Datenquellen verdrahten. Wir beginnen mit den Buckets und verwenden dafür die Liste `MicrosoftGraphPlannerBuckets` aus der Extension. Wir füllen nur die vier Eigenschaften aus - Tenant-ID, Client-ID, Client-Secret und die Plan-ID, die wir aus der URL geholt haben. Die Vorschau zeigt uns sofort die Buckets unseres Plans mit ihrer internen ID, dem Anzeigenamen und einem Order Hint.

![Konfiguration der Datenquelle für Microsoft-Graph-Planner-Buckets in Peakboard mit den Eigenschaften für Tenant, Client und Plan-ID sowie der Bucket-Vorschau](/assets/2026-07-06/peakboard-microsoft-graph-planner-buckets-data-source-configuration.png)

Die Aufgaben selbst funktionieren genauso, diesmal mit der Liste `MicrosoftGraphPlannerTasks` und denselben Verbindungseigenschaften. Die Vorschau liefert uns alle Metadaten der Aufgaben, die uns interessieren - den Titel, die Notizen, die Checkliste und noch eine ganze Menge mehr, eine Zeile pro Karte auf dem Board.

![Konfiguration der Datenquelle für Microsoft-Graph-Planner-Aufgaben in Peakboard mit Vorschau der Aufgabenmetadaten wie Titel, Notizen und Checkliste](/assets/2026-07-06/peakboard-microsoft-graph-planner-tasks-data-source-configuration.png)

Die rohen Aufgabendaten sind technisch vollständig, aber noch nicht besonders angenehm zu verarbeiten. Deshalb setzen wir einen kleinen Dataflow auf die Aufgabenliste, um die Daten in eine besser nutzbare Form zu bringen. Ein gutes Beispiel ist der Bucket: Eine Aufgabe trägt nur eine `bucketId`, und das ist für den Endanwender eine bedeutungslose Zeichenkette. Mit einem einfachen Lookup-Schritt gegen unsere Bucket-Liste übersetzen wir diese ID in den richtigen Bucket-Namen, sodass wir später "Executing" anzeigen können statt einer kryptischen Kennung.

![Peakboard-Dataflow, der eine Lookup-Spalte hinzufügt, die die Bucket-ID aus Planner in den lesbaren Bucket-Namen übersetzt](/assets/2026-07-06/peakboard-dataflow-lookup-column-bucket-id-to-bucket-name.png)

Dieselbe Idee wenden wir auf ein paar weitere Felder an. Die Priorität zum Beispiel kommt als nackte Zahl an, die niemand auf einem Dashboard sehen will. Mit einer kurzen Skriptspalte übersetzen wir sie in eine aussagekräftige Bezeichnung - Urgent, Important oder Normal - und stellen sogar ein farbiges Symbol davor, damit die Priorität auf einen Blick ins Auge springt.

![Skriptspalte im Peakboard-Dataflow, die die numerische Planner-Priorität in einen beschrifteten Wert mit farbigen Symbolen übersetzt](/assets/2026-07-06/peakboard-dataflow-translate-planner-priority-to-label-with-symbols.png)

## Mit Checklisten arbeiten

Eine Planner-Aufgabe kann auch eine Checkliste mit einzelnen Unterpunkten enthalten. Wenn eine Aufgabe eine hat, wird sie als einzelner JSON-String in der Spalte `checklist` geliefert, etwa so:

{% highlight json %}
[{"id":"1","title":"Formulate strategies and plans","isChecked":false,"orderHint":"WI"},{"id":"0","title":"Analyze the business organization and personnel","isChecked":false,"orderHint":"jO"}]
{% endhighlight %}

Das ist ganz normales JSON, also stehen uns alle üblichen Wege offen, an die Daten zu kommen. Wenn wir mit den einzelnen Checklistenpunkten als richtige Zeilen arbeiten wollen, können wir einen "Parse JSON"-Schritt in einen Dataflow einfügen und Peakboard den String in eine strukturierte Liste aufklappen lassen. Brauchen wir mehr Kontrolle oder wollen wir etwas Eigenes mit den Punkten anstellen, können wir den String alternativ einfach in einem Skript parsen. Welcher Weg auch immer besser zum Anwendungsfall passt, die Checklistendaten sind vollständig zugänglich.

## Die Daten darstellen

Wie die aufbereiteten Daten am Ende dargestellt werden, hängt ganz vom Anwendungsfall ab - das Beispiel unten ist nur eine von vielen Möglichkeiten. Meistens wird eine gestaltete Liste oder eine Kachelansicht verwendet, um die Aufgaben übersichtlich und dashboardgerecht anzuzeigen.

![Peakboard-Planner-Aufgaben-Dashboard, das Aufgaben als Kacheln mit Bucket, Priorität, Terminen und Fertigstellungsgrad zeigt](/assets/2026-07-06/peakboard-planner-task-dashboard-tile-view-example.png)

## Eine neue Aufgabe anlegen

Bisher haben wir nur Daten gelesen, aber mit der Extension können wir auch nach Planner zurückschreiben. Mit der Funktion `createTask` legen wir direkt aus einer Peakboard-Anwendung eine ganz neue Aufgabe an. Wir rufen die Funktion einfach als Building Block auf und übergeben die relevanten Parameter - den Titel, die Notizen, die ID des Ziel-Buckets, ein Fälligkeitsdatum, die IDs der zugewiesenen Personen und die Priorität.

![Peakboard Building Blocks, die die Funktion createTask mit den Parametern Titel, Notizen, Bucket, Fälligkeitsdatum, zugewiesene Person und Priorität aufrufen](/assets/2026-07-06/peakboard-building-blocks-create-planner-task-function.png)

Einen Moment später erscheint die neue Aufgabe in Planner genau dort, wo wir sie hingelegt haben, mit allen Werten, die wir übergeben haben. Von da an verhält sie sich wie jede andere Aufgabe auf dem Board.

![Neue Planner-Aufgabe, die aus einer Peakboard-Anwendung angelegt wurde und im Bucket Initiating erscheint](/assets/2026-07-06/microsoft-planner-new-task-created-from-peakboard.png)

Das Anlegen von Aufgaben ist nicht die einzige Schreiboperation. Die Extension bietet eine zweite Planner-Funktion, mit der wir eine Aufgabe von einem Bucket in einen anderen verschieben können - ideal, um ein touchfreundliches Board zu bauen, auf dem ein Werker eine Aufgabe mit einem einzigen Tippen in die nächste Phase befördern kann.

## Fazit

Microsoft Planner ist ein großartiges Beispiel dafür, wie weit wir Peakboard über seine eingebauten Datenquellen hinaus treiben können. Während die nativen Konnektoren für Kalender, Teams, ToDo und SharePoint die gängigsten Microsoft-365-Szenarien von Haus aus abdecken, füllt die Graph-Extension alles Übrige auf - und Planner ist nur einer von vielen Endpunkten, die wir auf diese Weise anzapfen können. Mit einer sauber konfigurierten Azure-Entra-App, ein paar Listen, etwas Feinschliff im Dataflow und den Funktionen zum Zurückschreiben verwandeln wir ein schlichtes Planner-Board in ein live aktualisiertes, interaktives Shopfloor-Dashboard. Wann immer die eingebauten Datenquellen nicht ganz weit genug reichen, ist die Graph-Extension der naheliegende nächste Schritt, um sie zu erweitern.
