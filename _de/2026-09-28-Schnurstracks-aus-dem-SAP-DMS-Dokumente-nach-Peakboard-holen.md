---
title: "SAP-DMS-Dokumente in einer Peakboard-Anwendung anzeigen"
description: "SAP DMS speichert Zeichnungen und Arbeitsanweisungen zum Material. Wir lesen ein Dokument mit einem eigenen Funktionsbaustein und zeigen es in Peakboard an."
date: 2026-09-28 00:00:00 +0000
en_url: /sap/sap-dms/
tags: sap usecase
image: /assets/2026-09-28/title.png
image_header: /assets/2026-09-28/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
downloads:
  - name: Z_PB_DOC_GET_BASE64.abap
    url: /assets/2026-09-28/Z_PB_DOC_GET_BASE64.abap
  - name: SAPTechnicalDrawingWithpdf.pbmx
    url: /assets/2026-09-28/SAPTechnicalDrawingWithpdf.pbmx
redirect_from:
  - /de/Schnurstracks-aus-dem-SAP-DMS-Dokumente-nach-Peakboard-holen.html
faq:
  - q: Was ist SAP DMS?
    a: "SAP DMS (Document Management System) ist die Dokumentenverwaltung von SAP ERP und SAP S/4HANA. Es speichert Dokumente wie Zeichnungen, Arbeitsanweisungen und Zertifikate als Dokumentinfosätze mit Metadaten, Versionen und Status, legt die Dateien selbst als Originale auf einem Content-Server ab und verknüpft jedes Dokument mit Geschäftsobjekten wie Materialien, Equipments oder Aufträgen."
  - q: Wie liest man Dokumente aus SAP DMS aus?
    a: "In SAP zeigt die Transaktion CV03N einen Dokumentinfosatz und seine Originale an. Von außen sucht ein Programm das Dokument zuerst über seine Objektverknüpfung in der Tabelle DRAD und liest dann die Originaldatei vom Content-Server, und genau das erledigt unser RFC-fähiger Funktionsbaustein Z_PB_DOC_GET_BASE64 für Peakboard in einem Aufruf."
  - q: Welche Funktionsbausteine bietet SAP DMS?
    a: "SAP DMS bietet freigegebene BAPIs für Dokumentinfosätze, zum Beispiel BAPI_DOCUMENT_CREATE2 zum Anlegen, BAPI_DOCUMENT_CHANGE2 zum Ändern, BAPI_DOCUMENT_GETDETAIL2 zum Lesen und BAPI_DOCUMENT_GETLIST zum Suchen. Für die Dateien gibt es Bausteine auf tieferer Ebene, etwa die CVAPI_DOC-Funktionsbausteine zum Ein- und Auschecken von Originalen und SCMS_DOC_READ zum Lesen von Inhalten vom Content-Server."
permalink: /de/sap/sap-dms/
---

SAP DMS (Dokumentenverwaltungssystem) speichert Dokumente wie technische Zeichnungen und Arbeitsanweisungen als Dokumentinfosätze, die mit Business-Objekten wie Materialien verknüpft sind; gepflegt werden sie in den Transaktionen `CV01N` bis `CV04N`. In diesem Artikel bauen wir den Funktionsbaustein `Z_PB_DOC_GET_BASE64`, der die Originaldatei als Base64-String liefert, und zeigen die aktuelle Zeichnung zu einem Material in einer Peakboard-Anwendung an.

SAP speichert nicht nur Stammdaten und Bewegungsdaten, sondern verwaltet über sein Document Management System (DMS) auch Dokumente. Oft sind das technische Zeichnungen, genauso gut können es aber Arbeitsanweisungen, Montageanleitungen, Prüfblätter oder Qualitätszertifikate sein. Jedes Dokument ist mit den Geschäftsobjekten verknüpft, zu denen es gehört, etwa mit einem Material oder einem Auftrag. So hängen immer die richtigen Unterlagen am richtigen Teil.

Auf dem Shopfloor ist das genau die Art von Information, die Werker vor sich haben müssen. In Peakboard holen wir solche Dokumente typischerweise für Werkerassistenz und Qualitätsprüfungen aus SAP: Wir zeigen die aktuelle Zeichnung direkt am Arbeitsplatz, führen einen Werker durch einen Montageschritt oder zeigen das Prüfblatt an, das ausgefüllt werden muss. Weil das Dokument direkt aus SAP kommt, sieht jeder immer die aktuelle, freigegebene Version statt eines veralteten Ausdrucks.

In diesem Artikel sehen wir uns an, wie wir ein Dokument aus dem SAP DMS holen und in einer Peakboard-Anwendung anzeigen.

## Was ist SAP DMS?

SAP DMS (Document Management System) ist der Teil von SAP ERP und SAP S/4HANA, der Dokumente neben den Geschäftsdaten verwaltet. Es baut auf wenigen Begriffen auf:

| Begriff | Bedeutung |
|---|---|
| Dokumentinfosatz | Der Stammsatz eines Dokuments mit Nummer, Art, Teil, Version, Beschreibung und Status |
| Dokumentart | Legt fest, welche Felder, Status und Dateitypen ein Dokument haben kann, zum Beispiel `DRW` für Zeichnungen |
| Original | Die eigentliche Datei, je nach Ablagekategorie auf einem Content-Server oder in der SAP-Datenbank gespeichert |
| Objektverknüpfung | Die Verbindung zwischen einem Dokument und einem Geschäftsobjekt wie einem Material, einem Equipment oder einem Auftrag |

Weil Dokumente versioniert und mit den Objekten verknüpft sind, die sie beschreiben, ist SAP DMS in der Fertigung oft die verbindliche Quelle für Zeichnungen und Arbeitsanweisungen. Wie neue Dokumente aus Peakboard hochgeladen werden, zeigt unser Artikel zum [SAP-DMS-Upload](/de/sap/sap-dms-upload/).

## Wie Dokumente in SAP gepflegt werden

Bevor wir etwas aus SAP herausholen, hilft es zu wissen, wie das Dokument überhaupt hineingekommen ist. Das DMS hält jede Datei in einem *Dokumentinfosatz*, der mit der Transaktion `CV01N` angelegt, mit `CV02N` geändert und mit `CV03N` angezeigt wird. Ein Dokumentinfosatz wird über vier Felder identifiziert: Dokumentnummer, Dokumentart, Dokumentteil und Version. Die Dokumentart verdient einen genaueren Blick: `DRW` und `DRM` sind beide Konstruktionszeichnungen, andere Arten decken Prüfblätter, Arbeitsanweisungen oder CAD-Modelle ab. Da ein Material mehrere Dokumente gleichzeitig tragen kann, ist es die Dokumentart, mit der wir später gezielt nach dem richtigen fragen.

Der Screenshot unten zeigt unser Beispiel in `CV02N`. Die obere Hälfte enthält die beschreibenden Daten, die untere Hälfte die Liste der *Originale*, also der eigentlichen Dateien hinter dem Satz. Zwei Spalten sind hier wichtig: die **Ablagekategorie** (in unserem Fall `DMS_C1_ST`) und der Dateiname. Bei der Ablagekategorie passieren die meisten Fehler. Wird ein Original hinzugefügt, speichert SAP zunächst nur einen Verweis auf die Datei auf dem lokalen PC. Teil des DMS wird sie erst, wenn sie über **Originals - Check In Original** eingecheckt und dabei eine Ablagekategorie gewählt wird. Fehlt dieser Schritt, sieht das Dokument im GUI völlig in Ordnung aus, auf dem Server liegt aber kein Inhalt - und jeder spätere Versuch, es zu lesen, schlägt fehl.
![SAP-Dokumentinfosatz in CV02N vom Typ DRW für Zeichnung R-1330 mit Original R-1330_Drawing.pdf in DMS_C1_ST für Peakboard](/assets/2026-09-28/cv02n-document-info-record.png)

Die zweite Hälfte der Geschichte ist der Reiter **Object Links**. Er verbindet das Dokument mit dem Geschäftsobjekt, das es beschreibt, in unserem Fall mit dem Materialstamm. Jede Objektart bekommt einen eigenen Unterreiter, sodass ein Dokument gleichermaßen mit einem Material, einem Equipment, einem Kunden oder einer Bestellung verknüpft sein kann. Unsere Zeichnung ist mit dem Material `R-1330` verknüpft, und genau diese Verknüpfung fragen wir später ab: Wir fragen SAP nicht nach einer Dokumentnummer, sondern nach "der Zeichnung, die zu diesem Material gehört".
![SAP CV02N, Reiter Object Links mit Unterreiter Material Master, der das Dokument mit Material R-1330 verknüpft, für Peakboard](/assets/2026-09-28/cv02n-object-link-material.png)

Dieselbe Verknüpfung lässt sich auch aus der anderen Richtung pflegen, im Materialstamm unter **Additional Data - Document Data**, und `CV04N` bietet eine Suche über alle Dokumentinfosätze. Technisch landet all das in zwei Tabellen: `DRAW` enthält die Dokumentinfosätze und `DRAD` die Objektverknüpfungen. Dort setzt auch unser Funktionsbaustein mit der Suche an.

## Den Funktionsbaustein bauen

Ein Dokument aus dem DMS zu holen, ist leider kein Einzeiler. Ein Dokumentinfosatz verweist nur indirekt auf seine Originaldatei: Die Objektverknüpfung in `DRAD` sagt uns, welches Dokument zu unserem Material gehört, `DMS_DOC2LOIO` löst dieses Dokument in eine logische Objekt-ID auf, `DMS_PH_CD1` macht aus der logischen ID eine physische samt Ablagekategorie, und erst dann kann uns `SCMS_DOC_READ` die eigentlichen Bytes liefern. Dazu kommt, dass SAP diese Bytes als rohe Binärblöcke zurückgibt, während eine Peakboard-Anwendung viel lieber einen Base64-String bekommt, den sie direkt in ein Bild-Control stecken kann.

Für jedes einzelne Dokument vier Aufrufe per XQL hintereinanderzuschalten, wäre mühsam. Deshalb packen wir das Ganze in einen kleinen, RFC-fähigen Funktionsbaustein. Wir übergeben das Objekt und seinen Schlüssel und bekommen den Dateinamen, die Dateigröße und den Dokumentinhalt als Base64 zurück: ein Aufruf, ein Ergebnis. Der vollständige Quellcode steht oben in diesem Artikel zum Download bereit; die folgende Anleitung zeigt, wie der Baustein in der Transaktion `SE37` angelegt wird.

Zuerst legen wir in `SE37` einen neuen Funktionsbaustein namens `Z_PB_DOC_GET_BASE64` an und ordnen ihn einer beliebigen Funktionsgruppe zu. Die eine Einstellung, auf die es wirklich ankommt, sitzt auf dem Reiter **Attributes**: Die Ablaufart muss **Remote-Enabled Module** sein, sonst kann Peakboard den Baustein nicht per RFC aufrufen. Das hat zur Folge, dass auch alle Import- und Exportparameter als Wert übergeben werden müssen.

Auf dem Reiter **Import** definieren wir die drei Parameter, die dem Baustein sagen, welches Dokument wir suchen. `IV_DOKOB` ist der SAP-Objekttyp, mit dem das Dokument verknüpft ist: `MARA` für ein Material, aber `EQUI` für ein Equipment oder `KNA1` für einen Kunden funktionieren genauso. `IV_OBJKY` enthält den Schlüssel dieses Objekts, und `IV_DOKAR` grenzt die Suche auf eine Dokumentart ein. Damit können wir das richtige Dokument wählen, wenn mehrere Dokumente am selben Material hängen, also zum Beispiel die Zeichnung als PDF statt derselben Zeichnung als Bild.
![SAP SE37, Reiter Import von Z_PB_DOC_GET_BASE64 mit IV_DOKOB, IV_OBJKY und IV_DOKAR, die Peakboard beim Aufruf befüllt](/assets/2026-09-28/se37-import-parameters.png)

Der Reiter **Export** liefert die Metadaten des gefundenen Dokuments zurück. `EV_DOKNR` und `EV_DOKAR` identifizieren den Dokumentinfosatz, `EV_FILENAME` liefert den ursprünglichen Dateinamen, aus dem wir später den MIME-Typ ableiten, und `EV_FILESIZE` enthält die tatsächliche Größe in Bytes. Diese Größe ist wichtiger, als sie aussieht: SAP füllt den letzten Binärblock mit Nullbytes auf, ohne die exakte Länge bekämen wir also eine beschädigte Datei.
![SAP SE37, Reiter Export von Z_PB_DOC_GET_BASE64 mit EV_DOKNR, EV_FILENAME, EV_FILESIZE und EV_DOKAR, die Peakboard empfängt](/assets/2026-09-28/se37-export-parameters.png)

Der Reiter **Tables** schließlich transportiert das Dokument selbst. Der Base64-String einer echten Zeichnung ist für ein einzelnes Feld viel zu lang, deshalb geben wir ihn in der SAP-Standardstruktur `SOLI` zurück, die 255 Zeichen pro Zeile aufnimmt. Ein kleines PDF ergibt eine Handvoll Zeilen, eine ordentliche PNG-Zeichnung einige hundert, und auf der Peakboard-Seite hängen wir sie einfach wieder zu einem String zusammen.
![SAP SE37, Reiter Tables von Z_PB_DOC_GET_BASE64 mit ET_BASE64 LIKE SOLI, das das Dokument als Base64 an Peakboard liefert](/assets/2026-09-28/se37-tables-parameter.png)

Außerdem legen wir zwei Ausnahmen an, `NOT_FOUND` und `READ_ERROR`, damit der Baustein kontrolliert abbricht, wenn kein Dokument mit dem Objekt verknüpft ist oder das Original nie im Content Server eingecheckt wurde. Ist die Schnittstelle vollständig, fügen wir den heruntergeladenen Quellcode in den Reiter **Source code** ein und aktivieren den Baustein. Ein kurzer Testlauf mit `IV_DOKOB = 'MARA'` und einer beliebigen Materialnummer sollte den Dateinamen, die Dateigröße und einen Stapel Base64-Zeilen zurückliefern.

## Die Peakboard-Anwendung bauen

Steht der Funktionsbaustein, ist die Peakboard-Seite erfreulich kurz. Wir legen eine einzige SAP-Datenquelle an, nennen wir sie `MySAPDocument`, und schreiben den Aufruf unseres Bausteins in ihre XQL-Anweisung:

```sql
EXECUTE FUNCTION 'Z_PB_DOC_GET_BASE64'
   EXPORTS
      IV_DOKOB = 'MARA',
      IV_OBJKY = '#[MaterialNr]#',
      IV_DOKAR = 'DRW'
   IMPORTS
      EV_DOKNR    INTO @DocNr,
      EV_DOKAR    INTO @DocType,
      EV_FILENAME INTO @FileName,
      EV_FILESIZE INTO @FileSize
   TABLES
      ET_BASE64 INTO @RETVAL
```

Zwei Syntaxelemente erledigen hier die Hauptarbeit, und sie zeigen in entgegengesetzte Richtungen. `#[MaterialNr]#` liest eine Peakboard-Variable *in* die Anweisung, bevor sie an SAP geschickt wird. So landet die Materialnummer, die der Benutzer am Bildschirm eintippt, als Objektschlüssel im Aufruf, und dieselbe Datenquelle funktioniert für jedes Material, ohne dass wir das XQL anfassen müssen. Die `@`-Namen gehen den umgekehrten Weg: Sie schreiben Ergebnisse *zurück* in Peakboard-Variablen. Weil unser Baustein die Metadaten als skalare Exportparameter zurückgibt, landen `EV_DOKNR`, `EV_DOKAR`, `EV_FILENAME` und `EV_FILESIZE` direkt in den Variablen `DocNr`, `DocType`, `FileName` und `FileSize`, während die Base64-Tabelle zu den Zeilen der Datenquelle selbst wird, mit einer einzigen Spalte namens `LINE`.

Eine Einstellung verdient Aufmerksamkeit: Der Reload-Status steht auf **Manual**. Diese Datenquelle soll SAP nicht im Hintergrund abfragen. Ein Dokument zu lesen, ist etwas, das der Benutzer bewusst anstößt, und wir lösen es gleich über einen Button aus. Die Vorschau rechts zeigt schon, was zurückkommt: eine lange Liste von Base64-Stücken, deren erstes mit `JVBERi0` beginnt. Das ist einfach `%PDF-` in Base64.
![Peakboard-SAP-Datenquelle mit Reload Manual, XQL-Aufruf von Z_PB_DOC_GET_BASE64 und Base64-Zeilen LINE in der Vorschau](/assets/2026-09-28/peakboard-sap-datasource-xql.png)

Der Rest der Anwendung baut auf diesen Variablen auf. `MaterialNr` ist die Eingabe: Ein Textfeld ist an sie gebunden, sodass alles, was der Benutzer eintippt, sofort der Datenquelle zur Verfügung steht. Die anderen vier sind Ausgaben und an Textblöcke gebunden; die Dateigröße bekommt ein Zahlenformat, das `bytes` anhängt und `N/A` anzeigt, solange noch nichts geladen wurde. Für das Dokument selbst platzieren wir ein **PDF viewer**-Control auf dem Bildschirm und lassen es auf ein kleines Platzhalter-PDF zeigen, das als Ressource hinterlegt ist. So zeigt das Control schon vor dem ersten Dokument etwas Sinnvolles an, statt leer herumzustehen.
![Peakboard Designer mit Datenquelle MySAPDocument, Variablen wie DocNr und MaterialNr sowie dem Button LOAD DOCUMENT](/assets/2026-09-28/peakboard-app-structure.png)

Alles läuft im `Tapped`-Skript des Buttons LOAD DOCUMENT zusammen. Es lädt die Datenquelle neu, klebt die Base64-Stücke wieder zu einem String zusammen und übergibt diesen String an den PDF-Viewer:

```lua
local i = 0
local Base64String = ''

data.MySAPDocument.reloadandawait()
for i = 0, data.MySAPDocument.count - 1 do
   Base64String = Base64String .. data.MySAPDocument[i].LINE
end
peakboard.log(Base64String)

screens['Screen1'].MyPDFControl.base64document = Base64String
```

`reloadandawait()` ist der entscheidende Aufruf: Er lädt synchron neu, sodass die Schleife darunter garantiert das Dokument sieht, das der Benutzer gerade angefordert hat, und nicht das vom vorherigen Klick. Die Schleife hängt dann die Spalte `LINE` der Reihe nach aneinander. Unser Funktionsbaustein hat den Base64-String ja genau deshalb in Stücke zu 255 Zeichen zerlegt, weil ein einzelnes Feld nie eine ganze Zeichnung aufnehmen könnte. Die letzte Zeile ist der Lohn der Mühe: Der PDF-Viewer hat eine Eigenschaft `base64document`, sodass wir den String direkt zuweisen können. Keine temporäre Datei, kein Pfad, kein Aufräumen.
![Peakboard-Lua-Skript an LOAD DOCUMENT, das reloadandawait aufruft, LINE-Zeilen verbindet und Base64 ans PDF-Control gibt](/assets/2026-09-28/peakboard-load-document-script.png)

## Zusammenfassung

Und das ist der komplette Weg hin und zurück. Der Benutzer tippt eine Materialnummer ein, tippt auf den Button, und einen Moment später steht die Zeichnung auf dem Bildschirm, die die Konstruktion im SAP DMS eingecheckt hat, zusammen mit Dokumentnummer, Dokumentart, Dateiname und Größe, alles aus demselben Aufruf.
![Peakboard-App mit SAP-DMS-Daten zu Material R-1330, Typ DRW, Datei R-1330_Drawing.pdf und Vorschau der Lüfterzeichnung](/assets/2026-09-28/peakboard-sap-dms-document-app.png)

Ein Detail ist im Screenshot zu sehen: SAP liefert die Dokumentnummer in ihrem internen Format zurück, mit führenden Nullen aufgefüllt. Das ist authentisch. Wer das auf einem Shopfloor-Bildschirm nicht haben möchte, entfernt die Nullen im Skript oder lässt den Funktionsbaustein die Nummer gleich formatiert zurückgeben.

Der naheliegende nächste Schritt ist, den Button loszuwerden. An einem echten Arbeitsplatz kommt die Materialnummer selten dadurch zustande, dass jemand sie eintippt: Sie kommt von einem Barcodescanner am Regal, aus dem Auftrag, den der Werker gerade gestartet hat, oder von einem Kanban-Behälter, der leer gescannt wurde. Fließt dieser Wert stattdessen in die Variable `MaterialNr`, erscheint einfach die richtige Zeichnung - immer in der aktuellen, freigegebenen Version, weil sie direkt aus SAP kommt.

## Weitere Artikel zu SAP DMS

Den Weg zurück nach SAP zeigt [SAP-DMS-Upload aus einer Peakboard-Anwendung](/de/sap/sap-dms-upload/): Dort wird ein Foto aus der Fertigung zu einem neuen Dokumentinfosatz. Alle SAP-Artikel liegen in unserem Ordner [SAP](/de/sap/).
