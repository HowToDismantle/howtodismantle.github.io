---
title: "Industrial Vibe Coding Tutorial mit Peakboard"
description: "Industrial Vibe Coding in Peakboard 4.3: Wir beschreiben eine App im Prompt, beantworten Rückfragen von Peakbot, verfeinern das Ergebnis und dokumentieren es."
date: 2026-06-15 00:00:00 +0200
en_url: /ai/industrial-vibe-coding-tutorial/
tags: ai
image: /assets/2026-06-15/title.png
image_header: /assets/2026-06-15/title.png
bg_alternative: true
read_more_links:
  - name: Peakboard 4.3 - Optimiert, verfeinert und bereit zum Skalieren
    url: /de/administration/releases/peakboard-4-3/
  - name: Offizielle Versionshistorie (Englisch)
    url: https://help.peakboard.com/misc/en-version-history.html
  - name: Artikel rund um KI (Englisch)
    url: /de/ki/
downloads:
  - name: CafeteriaSelfService.pbmx
    url: /assets/2026-06-15/CafeteriaSelfService.pbmx
redirect_from:
  - /de/Das-Industrial-Vibe-Coding-Tutorial-Peakboards-neues-Paradigma-in-der-Praxis.html
permalink: /de/ki/industrial-vibe-coding-tutorial/
---
Industrial Vibe Coding heißt, eine Peakboard-Anwendung in einfachen Worten zu beschreiben und Peakbot, den mit [Peakboard 4.3](/de/administration/releases/peakboard-4-3/) eingeführten KI-Assistenten, das Projekt erzeugen zu lassen, das sich dann mit weiteren Prompts verfeinern lässt. In diesem Tutorial bauen wir aus einem Prompt ein Selbstbedienungsterminal für die Kantine, beantworten Rückfragen von Peakbot, arbeiten im Designer weiter und erzeugen eine Projektdokumentation. Warum das eine generische KI-Web-App schlägt, zeigt unser Artikel zu [Vibe Coding für die Fertigung](/de/ki/vibe-coding-fertigung/).

Mit [Peakboard 4.3](/de/administration/releases/peakboard-4-3/) haben wir einen ersten Vorgeschmack auf Vibe Coding für industrielle Anwendungen bekommen. Statt Controls auf einen Bildschirm zu ziehen und Skripte von Hand zu verdrahten, beschreiben wir einfach, was wir wollen, und lassen Peakbot das Projekt für uns erzeugen. Es ist die erste Iteration dieser Funktion, und KI-gestützte Anwendungsentwicklung gehört zu den Kernprioritäten des Peakboard-Entwicklungsteams. Wir dürfen also in den kommenden Monaten mit einem stetigen Strom an Verbesserungen rechnen. Alles in diesem Artikel entspricht dem Stand von Juni 2026.

## Am Anfang steht ein Prompt

Vibe Coding findet direkt auf der Startseite des Peakboard Designers statt, in einem Bereich namens "Create with AI". Wir geben eine freie Beschreibung der Anwendung ein, die wir bauen wollen, wählen optional ein Theme und eine Zielauflösung und klicken auf Generate. Im Beispiel unten skizzieren wir ein Selbstbedienungsterminal für die Kantine: Mitarbeiter blättern nach Kategorien durch den Tagesspeiseplan, sehen Allergene und Nährwerte in einem Popup, wählen ein Abholzeitfenster und bestätigen die Bestellung mit ihrer Ausweisnummer. Dazu kommt eine PIN-geschützte Küchenansicht, die eingehende Bestellungen in der Reihenfolge der Zubereitung anzeigt.

![Startseite des Peakboard Designer mit Create with AI, Prompt für ein Kantinenterminal, Theme Dark und Größe 1920 mal 1080](/assets/2026-06-15/peakboard-designer-create-with-ai-panel-cafeteria-prompt.png)

## Peakbot fragt nach

Wer schon mit Claude oder ChatGPT gearbeitet hat, erkennt wieder, was als Nächstes passiert. Bevor Peakbot das Projekt blind erzeugt, stellt er ein paar Rückfragen, um die mehrdeutigen Teile des Prompts zu klären. In unserem Kantinenszenario drehen sich die beiden offenen Fragen um Daten: Woher kommen Gerichte, Kategorien, Allergene und Nährwerte, und wo sollen die bestätigten Bestellungen gespeichert werden, damit die Küchenansicht sie abholen kann?

![Peakbot fragt nach Speiseplandaten und Bestellspeicherung im Peakboard Hub, mit Antwortchips wie Static list und SQL Server](/assets/2026-06-15/peakbot-clarifying-questions-data-source-order-storage.png)

Für einen ersten Wurf ist es fast immer eine gute Idee, bei lokalen Listen und Beispieldaten zu bleiben. Die Anwendung nimmt so viel schneller Gestalt an, und den echten SQL Server, die REST-API oder die Peakboard-Hub-Liste können wir später einsetzen, sobald Layout und Logik stimmen.

## Die erste Version im Designer

Wenige Augenblicke nachdem wir unsere Auswahl bestätigt haben, übergibt uns Peakbot ein vollständiges Projekt. Links im Explorer sehen wir die Variablenlisten (CurrentOrder, MenuItems, OrderQueue, TimeSlots und so weiter), eine Reihe von Skripten und Funktionen zum Wechseln der Tabs, Hinzufügen von Gerichten, Aktualisieren der Summe und Absenden von Bestellungen sowie die beiden Bildschirme, die wir angefordert haben. Im Vorschaufenster läuft bereits eine funktionierende Version des Terminals mit dem Speiseplan in Tabs, Gerichtskarten und einem Bestellbereich.

![Peakboard Designer mit dem erzeugten Kantinenprojekt samt Variablen, Skripten und einer Live-Vorschau des laufenden Terminals](/assets/2026-06-15/peakboard-designer-generated-cafeteria-project-with-preview.png)

## Mit weiteren Prompts iterieren

Vibe Coding ist nach der ersten Generierung nicht vorbei. Wir sprechen weiter mit Peakbot, um die Anwendung zu verfeinern, genau so, wie wir in jedem anderen KI-Assistenten ein Stück Code verfeinern würden. Ein kurzer Blick auf den Bestellbildschirm zeigt ein kleines, aber störendes Problem: Die "Add"-Buttons auf den Gerichtskarten haben einen unschönen Zeilenumbruch, mit dem Pluszeichen in der einen Zeile und dem Wort "Add" in der nächsten.

![Erzeugte Peakboard-Kantinenkarten der Kategorie Sides, deren Add-Buttons das Pluszeichen über den Text umbrechen](/assets/2026-06-15/peakboard-cafeteria-add-button-word-wrap-issue.png)

Statt die Eigenschaften der Buttons zu öffnen und von Hand anzupassen, sagen wir Peakbot einfach, was wir geändert haben wollen. Ein einziger Satz im Chat genügt: nur das Pluszeichen verwenden, kein Text.

![Peakbot-Chat im Peakboard Designer mit Folge-Prompt: Umbruch der Add-Buttons beheben und nur das Pluszeichen verwenden](/assets/2026-06-15/peakbot-chat-prompt-fix-add-button-plus-symbol-only.png)

Peakbot bearbeitet das Projekt direkt, und beim nächsten Blick in die Vorschau sind die Buttons sauber, kompakt und auf allen Gerichtskarten einheitlich.

![Peakboard-Kantinenkarten der Kategorie Mains wie Grilled Chicken mit korrigierten Buttons, die nur ein Pluszeichen zeigen](/assets/2026-06-15/peakboard-cafeteria-add-buttons-fixed-plus-symbol-only.png)

## Projektdokumentation erzeugen

Sobald das Projekt Form annimmt, können wir Peakbot bitten, die Dokumentation für uns zu schreiben. Ein kurzer Prompt wie "Can you generate a documentation for me?" reicht aus, und Peakbot stellt eine umfassende Beschreibung zusammen, die sowohl den fachlichen Zweck der Anwendung als auch den technischen Hintergrund abdeckt. Wir bekommen eine Beschreibung dessen, was der Kiosk tut, welche Bildschirme es gibt, welche Variablen welchen Teil des Zustands halten und wie die Skripte zusammenspielen.

![Peakbot beantwortet die Bitte um Dokumentation mit der Projektdokumentation Cafeteria Self-Service Kiosk der Peakboard-App](/assets/2026-06-15/peakbot-generated-project-documentation-cafeteria-self-service-kiosk.png)

Dass Peakbot einen so stimmigen Überblick liefern kann, liegt daran, dass er nicht nur das fertige XML des Projekts betrachtet. Während des Designprozesses nutzt er die im Peakboard Designer eingebaute Beschreibungsfunktion, um jede Entität, die er anlegt, zu benennen und zu erklären. Jede Variable, jedes Skript und jedes Control bekommt eine verständliche Beschreibung, die wir über das kleine Info-Symbol neben dem Eintrag im Explorer einsehen können. Die ersten Beschreibungen schreibt Peakbot, aber wir können sie jederzeit bearbeiten, und die nächste Vibe-Coding-Runde greift unsere Änderungen als zusätzlichen Kontext auf.

![Explorer im Peakboard Designer mit geöffnetem Beschreibungsdialog der Variable BadgeNumber, der ihren Zweck erklärt](/assets/2026-06-15/peakboard-designer-variable-description-dialog-badge-number.png)

## Fazit

Wir sind überzeugt, dass industrielles Vibe Coding einen großen Teil der manuellen Anwendungsentwicklung in sehr kurzer Zeit ablösen wird. Dass wir gerade beim Ansatz von Peakboard so optimistisch sind, liegt an zwei Designentscheidungen.

Erstens behalten wir die volle Kontrolle darüber, was KI-generiert und was von Hand gebaut ist. Es gibt keine Blackbox. Wir können ein Projekt manuell beginnen, es an Peakbot übergeben, damit er ein Feature ergänzt oder einen Bildschirm aufräumt, und das Ergebnis danach wieder von Hand feinjustieren. Es geht auch andersherum: Wir starten mit einem Prompt und tauchen dann in den Code-Editor und den Designer ein, um die Details zu verfeinern. Viele andere KI-Tools zwingen uns in eine Alles-oder-nichts-Beziehung zum Generator, und das ist genau das Gegenteil davon, wie Engineering-Arbeit tatsächlich abläuft.

Zweitens ist Low-Code nicht tot. Das Gegenteil ist der Fall. Vibe Coding funktioniert am besten auf einem starken Low-Code-Fundament, bei dem jedes generierte Artefakt etwas ist, das wir mit denselben Werkzeugen untersuchen, bearbeiten und nachvollziehen können, die wir schon immer verwendet haben. Peakbot produziert keinen undurchsichtigen Haufen generierter Logik. Er produziert Variablen, Skripte und Controls, die genau so aussehen wie die, die wir selbst gebaut hätten, nur schneller. Genau das macht die Kombination aus Low-Code und KI so stark.
