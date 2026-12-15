---
title: "Datensouveränität und was Peakboard dazu beiträgt"
description: "Datensouveränität heißt Kontrolle darüber, wo Daten entstehen, verarbeitet und gespeichert werden. Wir erklären den Begriff und was Peakboard am Edge beiträgt."
date: 2026-08-03 00:00:00 +0200
en_url: /administration/data-sovereignty/
tags: bestpractice administration
image: /assets/2026-08-03/title.png
image_header: /assets/2026-08-03/title.png
bg_alternative: true
read_more_links:
  - name: Vibe Coding für die Werkshalle - Warum Peakboard eine generische KI-Web-App schlägt
    url: /de/Vibe-Coding-fuer-die-Werkshalle-Warum-Peakboard-eine-generische-KI-Web-App-schlaegt.html
  - name: Versionskontrolle ohne Git - Ablage der Projektdateien im Hub
    url: /de/administration/versionskontrolle/
  - name: Weitere Artikel rund um Best Practices (Englisch)
    url: /category/bestpractice
redirect_from:
  - /de/Datensouveraenitaet-zerlegt-Wo-Peakboard-ins-Bild-passt.html
permalink: /de/administration/datensouveraenitaet/
---
Datensouveränität heißt Kontrolle darüber, wo Daten entstehen und verarbeitet werden, wer darauf zugreifen kann und welches Recht für sie gilt, und ist damit eine Frage der Architektur statt einer Einstellung. Peakboard unterstützt sie, weil es Daten auf der Box im eigenen Netzwerk verarbeitet, direkt an der Quelle liest, auch offline weiterarbeitet und auf offene Standards setzt. In diesem Artikel gehen wir diese Argumente durch und zeigen, wo ihre Grenzen liegen.

In diesem Artikel nehmen wir einen Begriff auseinander, der in fast jedem Beschaffungsgespräch auftaucht, aber selten richtig erklärt wird: Datensouveränität. Er klingt wie ein höfliches Synonym für Datenschutz, ist aber nicht ganz dasselbe. Bei Souveränität geht es um Kontrolle - wer entscheidet, wo unsere Daten entstehen, wo sie verarbeitet werden, wer darauf zugreifen kann und welches Recht für sie gilt. So betrachtet ist sie kein Häkchen in einem Einstellungsmenü mehr, sondern eine Frage der Architektur. Und genau solche Dinge schrauben wir in diesem Blog gerne auf, um hineinzuschauen.

Öffnen wir also die Box und sehen uns an, warum eine Industrieplattform wie Peakboard hier tatsächlich etwas beizutragen hat.

## Es beginnt am Edge

Das stärkste Argument ist zugleich das einfachste. Peakboard verarbeitet und visualisiert Daten dort, wo sie entstehen - auf der Box, auf lokaler Hardware im eigenen Netzwerk, direkt neben der Maschine oder der Linie. Nichts in der Architektur schiebt Daten erst in eine Cloud, bevor sie nützlich werden können. Das ist wichtiger, als es zunächst aussieht. Auf vielen Plattformen ist Souveränität etwas, das Teams nachträglich anflanschen, indem sie Berechtigungen verschärfen und Auftragsverarbeitungsverträge Zeile für Zeile lesen. Bei einem Edge-first-Design ist der lokale Zustand die Voreinstellung. Wir steigen nicht aus einem Datenexodus aus; es hat nie einen gegeben.

## Aus der Quelle lesen, statt eine Schattenkopie aufzubauen

Über seine Konnektoren - SPS, OPC UA, SAP, SQL, MQTT - liest Peakboard direkt aus den Systemen, in denen unsere Daten ohnehin liegen. Es besteht nicht darauf, alles in ein zweites, zentrales Repository zu kopieren, das dann eigens abgesichert, verwaltet und rechtlich verantwortet werden muss. Die Daten bleiben in ihren angestammten Systemen. Das hält die Angriffsfläche klein und verringert die Zahl der Stellen, an denen die Kontrolle unbemerkt entgleiten kann. Weniger Kopien, weniger Verantwortliche, weniger unangenehme Fragen im Audit.

Dabei gibt es auch einen angenehmen Nebeneffekt. Eine Visualisierung oder ein Stück Logik braucht meist nur eine Handvoll Werte, also holen wir die wenigen Datenpunkte, die wir tatsächlich verwenden, statt den gesamten Bestand zu exportieren. Das passt fast wie zufällig zum Grundsatz der Datenminimierung aus der DSGVO.

## Es funktioniert auch mit gezogenem Kabel

Viele OT-Umgebungen sind bewusst isoliert, manche sind komplett air-gapped. Peakboard läuft in diesen Umgebungen. Eine dauerhafte Internetverbindung ist für Peakboard keine Voraussetzung, um seine Arbeit zu erledigen. Für kritische Infrastrukturen, für regulierte Branchen und für jedes Sicherheitsteam, das Netzwerksegmentierung ernst nimmt, ist das ein konkretes Souveränitätsargument und kein Marketingargument: Die Plattform verlangt nicht stillschweigend eine ausgehende Verbindung, um zu funktionieren.

## Die Verarbeitung findet unter unserem Dach statt

Transformation, Aggregation und Bereinigung - Lua-Skripting und alles drumherum - laufen lokal. Die eigentliche Arbeit, aus rohen Signalen etwas Aussagekräftiges zu machen, findet auf Hardware statt, die wir kontrollieren, und nicht in einem entfernten Dienst, dessen Standort und Innenleben wir nicht steuern können. Bei Souveränität geht es nicht nur darum, wo Daten im Ruhezustand liegen; es geht darum, wo mit ihnen gearbeitet wird.

## Offene Standards verhindern, dass wir in der Falle sitzen

Die Anbindung über offene Protokolle wie OPC UA und MQTT bedeutet, dass wir Herr über unsere eigene Systemlandschaft bleiben. Das ist der Teil der Souveränität, den man gerne vergisst: Unabhängigkeit betrifft nicht nur den Speicherort der Daten, sondern auch die Frage, ob wir an die proprietären Schnittstellen eines einzelnen Herstellers gebunden sind. Offene Standards bedeuten, dass wir es uns später anders überlegen können, ohne den ganzen Stack auseinanderbrechen zu müssen.

## Das juristische Argument

Peakboard ist ein deutscher Hersteller, der im Geltungsbereich des EU-Rechts und der DSGVO agiert. Im Schatten von Schrems II und dem US CLOUD Act zählt das immer dann, wenn Peakboard mit Lösungen verglichen wird, deren Datenverarbeitung womöglich unter eine ausländische Rechtsordnung fällt - besonders bei öffentlichen Ausschreibungen oder überall dort, wo die KRITIS-Regeln gelten.

## Der ehrliche Teil

Eine Schraube sollten wir nicht verstecken. Souveränität ist letztlich eine Eigenschaft der Konfiguration, kein Aufkleber auf der Verpackung. Die Architektur ermöglicht ein sehr hohes Maß an Datenkontrolle - erzwingt es aber nicht für uns. Sobald wir Cloud-Komponenten einbinden oder Daten an einen externen Dienst weiterleiten, verschiebt sich das Bild, und das ist eine völlig legitime Entscheidung, solange es eine Entscheidung bleibt. Cloud und zentrale Verwaltung bleiben in der Peakboard-Welt Optionen; sie sind nicht der Eintrittspreis.

Die stärkste Aussage lautet also nicht "Peakboard ist souverän". Sie ist besser und ehrlicher: Peakboard liefert uns die Architektur, und wir entscheiden, wie souverän wir sein wollen. Und wenn wir darüber nachdenken, ist das genau das, was Souveränität von Anfang an bedeuten sollte.
