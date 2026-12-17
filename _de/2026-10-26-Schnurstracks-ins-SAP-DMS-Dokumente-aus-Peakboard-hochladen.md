---
title: "SAP-DMS-Upload aus einer Peakboard-Anwendung"
description: "SAP-DMS-Upload aus der Fertigung: Ein eigener Funktionsbaustein legt einen Dokumentinfosatz an, verknüpft ihn mit dem Material und checkt die Datei ein."
date: 2026-10-26 00:00:00 +0000
en_url: /sap/sap-dms-upload/
tags: sap usecase
image: /assets/2026-10-26/title.png
image_header: /assets/2026-10-26/title.png
bg_alternative: true
read_more_links:
  - name: Artikel rund um SAP
    url: /de/sap/
  - name: Schnurstracks aus dem SAP DMS - Dokumente nach Peakboard holen
    url: /de/sap/sap-dms/
downloads:
  - name: Z_PB_DOC_CREATE_BASE64.abap
    url: /assets/2026-10-26/Z_PB_DOC_CREATE_BASE64.abap
  - name: SAPDMSUpload.pbmx
    url: /assets/2026-10-26/SAPDMSUpload.pbmx
redirect_from:
  - /de/Schnurstracks-ins-SAP-DMS-Dokumente-aus-Peakboard-hochladen.html
permalink: /de/sap/sap-dms-upload/
---

Ein SAP-DMS-Upload von außerhalb von SAP braucht drei Schritte: einen Dokumentinfosatz anlegen, ihn mit einem Business-Objekt wie einem Material verknüpfen und die Datei im Content-Server einchecken. In diesem Artikel packen wir diese Schritte in den Funktionsbaustein `Z_PB_DOC_CREATE_BASE64` und rufen ihn aus einer Peakboard-Anwendung auf, die ein Foto oder PDF als Base64-String hochlädt.

In unserem [letzten Artikel zum SAP DMS](/de/sap/sap-dms/) haben wir technische Zeichnungen aus dem SAP Document Management System geholt und auf einen Shopfloor-Bildschirm gebracht. Damit ist die lesende Seite abgedeckt: Der Werker sieht die aktuelle, freigegebene Zeichnung zu dem Teil, das vor ihm liegt.

Aber auch auf dem Shopfloor entstehen Dokumente. Ein Qualitätsprüfer fotografiert ein Teil, das eine Prüfung bestanden hat oder durchgefallen ist, ein Werker scannt ein unterschriebenes Prüfblatt, oder eine Station erzeugt am Ende einer Charge einen kleinen Bericht. All das gehört ins SAP, verknüpft mit dem Material, das es beschreibt, damit jeder, der sich dieses Material später ansieht, die Dokumente direkt neben der Zeichnung findet.

In diesem Artikel drehen wir die Richtung um. Wir bauen einen Funktionsbaustein, der ein Dokument als Base64-String entgegennimmt, einen Dokumentinfosatz anlegt, ihn mit einem Material verknüpft und die Datei im SAP Content Server eincheckt. Danach bauen wir eine Peakboard-Anwendung, die ein Prüffoto zu einer beliebigen eingetippten Materialnummer hochlädt.

## Warum wir einen eigenen Funktionsbaustein brauchen

Der naheliegende erste Kandidat ist `BAPI_DOCUMENT_CREATE2`. Er legt einen Dokumentinfosatz an und kann ihn im selben Aufruf mit einem Material verknüpfen. Seine Schwachstelle ist die Originaldatei: Er erwartet einen Pfad zu einer Datei auf dem Applikationsserver oder einem Frontend-PC, nicht den Inhalt selbst. Eine Peakboard Box hat keine Möglichkeit, eine Datei in einem SAP-Dateisystem abzulegen.

Der zweite Kandidat ist `CVAPI_DOC_CHECKIN`. Er kann den Dateiinhalt als interne Tabelle entgegennehmen, und genau das wollen wir. Allerdings checkt er ein Original nur in ein bereits vorhandenes Dokument ein, und er erwartet den Inhalt als rohe Binärblöcke statt als Text.

Also kombinieren wir beide in einem kleinen, RFC-fähigen Wrapper. Unser Funktionsbaustein bekommt den Inhalt als Base64 in Zeilen zu 255 Zeichen, also im selben Format, das unser Download-Baustein aus dem letzten Artikel zurückgibt. Er dekodiert den String, legt den Dokumentinfosatz samt Objektverknüpfung an und checkt anschließend den Inhalt ein. Ein Aufruf aus Peakboard, ein neues Dokument in SAP.

## Den Funktionsbaustein in SAP anlegen

Alle Schritte finden in der Transaktion `SE37` statt. Wer sich das Abtippen sparen will, findet den vollständigen Quellcode oben in diesem Artikel zum Download; die Schnittstelle müssen wir aber trotzdem wie unten beschrieben anlegen.

### Schritt 1: Den Funktionsbaustein anlegen

Wir geben den Namen `Z_PB_DOC_CREATE_BASE64` ein und klicken auf **Create**. SAP fragt nach einer Funktionsgruppe und einem Kurztext. Jede Funktionsgruppe im Kundennamensraum ist geeignet; wir verwenden `ZPEAKBOARD`, dieselbe Gruppe wie für unseren Download-Baustein. Fragt das System nach einem Transportauftrag, ordnen wir den Baustein einem zu.
![SAP SE37, Dialog Create Function Module mit Z_PB_DOC_CREATE_BASE64, Funktionsgruppe ZPEAKBOARD und Kurztext für Peakboard](/assets/2026-10-26/se37-create-function-module.png)

### Schritt 2: Remotefähig machen

Auf dem Reiter **Attributes** setzen wir die Ablaufart auf **Remote-Enabled Module**. Ohne diese Einstellung kann Peakboard den Baustein nicht per RFC aufrufen. Das hat zur Folge, dass alle Import- und Exportparameter als Wert übergeben werden müssen; in den nächsten Schritten setzen wir deshalb bei jedem von ihnen den Haken bei **Pass Value**.
![SAP SE37, Reiter Attributes von Z_PB_DOC_CREATE_BASE64 mit Remote-Enabled Module, damit Peakboard es per RFC aufruft](/assets/2026-10-26/se37-attributes-remote-enabled.png)

### Schritt 3: Importparameter

Die Importparameter sagen dem Baustein, wohin das Dokument gehört und wie es heißt.

| Parameter | Typisierung | Bezugstyp | Vorschlagswert | Optional |
|---|---|---|---|---|
| `IV_DOKOB` | LIKE | `DRAD-DOKOB` | `'MARA'` | ja |
| `IV_OBJKY` | LIKE | `DRAD-OBJKY` | | nein |
| `IV_DOKAR` | TYPE | `DOKAR` | `'DRW'` | ja |
| `IV_DESCRIPTION` | LIKE | `BAPI_DOC_DRAW2-DESCRIPTION` | | ja |
| `IV_FILENAME` | LIKE | `CVAPI_DOC_FILE-FILENAME` | | nein |
| `IV_DAPPL` | LIKE | `CVAPI_DOC_FILE-DAPPL` | | ja |
| `IV_STORAGE_CAT` | LIKE | `CVAPI_DOC_FILE-STORAGE_CAT` | `'DMS_C1_ST'` | ja |

`IV_DOKOB` und `IV_OBJKY` identifizieren das Geschäftsobjekt: `MARA` plus Materialnummer für ein Material, aber ein Equipment oder ein Kunde funktioniert genauso. `IV_DOKAR` ist die Dokumentart des neuen Satzes. `IV_FILENAME` ist der Name, den die Datei in SAP bekommt, und aus ihrer Endung wird auch die Workstation-Anwendung ermittelt (`.pdf` wird zu `PDF`, `.jpg` zu `JPG`), sofern wir `IV_DAPPL` nicht explizit übergeben. `IV_STORAGE_CAT` ist die Ablagekategorie auf dem Content Server. Hier lohnt ein Blick darauf, welche Kategorien im eigenen System eingerichtet sind; `DMS_C1_ST` ist der SAP-Standard.
![SAP SE37, Reiter Import von Z_PB_DOC_CREATE_BASE64 mit sieben Parametern von IV_DOKOB bis IV_STORAGE_CAT, die Peakboard füllt](/assets/2026-10-26/se37-import-parameters.png)

### Schritt 4: Exportparameter

Die Exportparameter liefern den Schlüssel des Dokuments zurück, das der Baustein gerade angelegt hat.

| Parameter | Typisierung | Bezugstyp |
|---|---|---|
| `EV_DOKNR` | TYPE | `DOKNR` |
| `EV_DOKVR` | TYPE | `DOKVR` |
| `EV_DOKTL` | TYPE | `DOKTL_D` |

![SAP SE37, Reiter Export von Z_PB_DOC_CREATE_BASE64 mit EV_DOKNR, EV_DOKVR und EV_DOKTL, die Peakboard nach dem Upload erhält](/assets/2026-10-26/se37-export-parameters.png)

### Schritt 5: Tabellenparameter

Zwei Tabellen vervollständigen die Schnittstelle: der eingehende Dokumentinhalt und die ausgehenden Meldungen.

| Parameter | Typisierung | Bezugstyp |
|---|---|---|
| `IT_BASE64` | LIKE | `SOLI` |
| `ET_RETURN` | LIKE | `BAPIRET2` |

`SOLI` ist eine Standardstruktur mit einem einzigen Zeichenfeld von 255 Zeichen; deshalb schneiden wir den Base64-String in Stücke dieser Länge. `ET_RETURN` verwendet die übliche BAPI-Meldungsstruktur, sodass Peakboard am Meldungstyp erkennen kann, ob der Aufruf erfolgreich war oder nicht.
![SAP SE37, Reiter Tables von Z_PB_DOC_CREATE_BASE64 mit IT_BASE64 LIKE SOLI und ET_RETURN LIKE BAPIRET2 für Peakboard](/assets/2026-10-26/se37-tables-parameters.png)

### Schritt 6: Quellcode

Wir laden den Quellcode [Z_PB_DOC_CREATE_BASE64.abap](/assets/2026-10-26/Z_PB_DOC_CREATE_BASE64.abap) herunter und fügen alles zwischen dem generierten Schnittstellenkommentar und `ENDFUNCTION` in den Reiter **Source code** ein. Danach führen wir die Syntaxprüfung aus (**Ctrl+F2**) und aktivieren den Baustein (**Ctrl+F3**).

Der Code läuft in sechs Schritten ab. Er dekodiert den Base64-String und bricht sofort ab, wenn nichts angekommen ist, damit ein leerer Aufruf niemals ein leeres Dokument hinterlässt. Er füllt numerische Materialnummern mit führenden Nullen auf, weil SAP sie so in der Objektverknüpfung speichert. Er ermittelt die Workstation-Anwendung aus der Dateiendung. Er legt den Dokumentinfosatz und die Objektverknüpfung mit `BAPI_DOCUMENT_CREATE2` an und schreibt sie per Commit fest. Er teilt den Binärinhalt in Blöcke zu 2550 Bytes auf, der Größe des Datenfelds in `DRAO`. Und schließlich checkt er den Inhalt mit `CVAPI_DOC_CHECKIN` ein und teilt ihm mit `PF_CONTENT_PROVIDE = 'TBL'` mit, dass die Datei als interne Tabelle kommt.
![SAP SE37, Reiter Source code von Z_PB_DOC_CREATE_BASE64 für Peakboard mit ABAP-Schnittstelle und No syntax errors found](/assets/2026-10-26/se37-source-code-activated.png)

### Schritt 7: Test in SE37

Bevor wir zu Peakboard wechseln, ist ein kurzer Test in `SE37` (**F8**) die eine Minute wert. Dabei gibt es eine Falle: Auf dem Testbild muss der Haken bei **Uppercase/Lowercase** gesetzt sein. Ohne ihn wandelt SAP alle Eingaben in Großbuchstaben um, und ein Base64-String in Großbuchstaben dekodiert zu Datenmüll. Aus Peakboard heraus spielt das keine Rolle, denn RFC-Aufrufe lassen die Groß- und Kleinschreibung unangetastet.
![SAP-SE37-Testbild von Z_PB_DOC_CREATE_BASE64 mit aktiviertem Uppercase/Lowercase und Testwerten vor dem Peakboard-Einsatz](/assets/2026-10-26/se37-test-uppercase-lowercase.png)

Ein Hinweis zu `CVAPI_DOC_CHECKIN`: Anders als die BAPIs ist er von SAP nicht für die Verwendung durch Kunden freigegeben. Er funktioniert zuverlässig und existiert schon seit vielen Releases, aber SAP garantiert seine Schnittstelle nicht über Upgrades hinweg. Nach einem größeren Upgrade lohnt es sich, den Test oben noch einmal auszuführen.

## Die Peakboard-Anwendung bauen

Die Beispielanwendung steht oben in diesem Artikel zum Download bereit. Sie zeigt ein Prüffoto, nimmt eine Materialnummer entgegen und lädt das Foto auf Knopfdruck nach SAP hoch. Die SAP-Verbindung im Download ist anonymisiert; vor dem Ausprobieren müssen also das eigene System und der eigene Benutzer eingetragen werden.

Der Aufbau ist einfach. Es gibt eine SAP-Datenquelle namens `MySAPDocument` und eine Handvoll Variablen: `MaterialNr` ist an das Textfeld gebunden, `DocNr`, `DocType`, `FileName` und `FileSize` zeigen das Ergebnis an, und `Base64Table` transportiert das Dokument nach SAP. Das Foto selbst ist eine Ressource namens `inspection_photo_jpg`, und ein Bild-Control zeigt es auf dem Bildschirm an.
![Peakboard-Designer-Projekt SAPDMSUpload mit MySAPDocument, Variablen wie Base64Table und der Ressource inspection_photo_jpg](/assets/2026-10-26/peakboard-upload-app-structure.png)

Die Datenquelle ruft unseren Funktionsbaustein auf. Materialnummer und Dateiname kommen über die Platzhaltersyntax `#[...]#` aus Variablen, und ebenso die komplette Inhaltstabelle:

```sql
EXECUTE FUNCTION 'Z_PB_DOC_CREATE_BASE64'
   EXPORTS
      IV_DOKOB = 'MARA',
      IV_OBJKY = '#[MaterialNr]#',
      IV_DOKAR = 'DRW',
      IV_DESCRIPTION = 'Upload from Peakboard',
      IV_FILENAME = '#[FileName]#'
   IMPORTS
      EV_DOKNR INTO @DocNr
   TABLES
      IT_BASE64 = #[Base64Table]#,
      ET_RETURN INTO @RETVAL
```

![Peakboard-Dialog Edit statement mit XQL, das Z_PB_DOC_CREATE_BASE64 aufruft und MaterialNr, FileName und Base64Table übergibt](/assets/2026-10-26/peakboard-upload-xql-statement.png)

`IT_BASE64 = #[Base64Table]#` ist die interessante Zeile. Ein Tabellenparameter wird in XQL als Liste von Zeilen geschrieben, wobei die erste Zeile die Spaltennamen enthält: `(('LINE'),('first chunk'),('second chunk'),...)`. Wir lassen ein Skript dieses Literal zusammenbauen und in der Variablen `Base64Table` ablegen, und Peakboard setzt es unmittelbar vor dem Aufruf in die Anweisung ein. Die Tabelle `ET_RETURN` wird zum Ergebnis der Datenquelle, sodass wir die SAP-Meldung anschließend daraus lesen können.

Den Reload-Status der Datenquelle setzen wir auf **Manual**. Jedes Neuladen legt ein neues Dokument in SAP an, also soll es nur laufen, wenn der Benutzer es ausdrücklich anstößt. Aus demselben Grund hat die Variable `Base64Table` den Vorschlagswert `(('LINE'),(''))`: eine Tabelle mit einer leeren Zeile. Sollte die Datenquelle doch einmal versehentlich neu laden, findet der Funktionsbaustein keinen Inhalt und gibt einen Fehler zurück, bevor er irgendetwas anlegt. Die Vorschau im Screenshot zeigt genau diesen Fall. Ein Kopf ganz ohne Zeile, `(('LINE'))`, funktioniert übrigens nicht; der XQL-Parser braucht mindestens eine Zeile.
![Peakboard-SAP-Datenquelle MySAPDocument mit Reload state Manual und XQL-Aufruf von Z_PB_DOC_CREATE_BASE64](/assets/2026-10-26/peakboard-upload-datasource.png)

Der eigentliche Upload passiert im `Tapped`-Skript des Buttons **UPLOAD IMAGE**:

```lua
local b64 = file.readbase64('R4EF72A9059184DF9A9D54C420EE5E50F')

-- Split the Base64 string into 255 character chunks (SOLI rows of IT_BASE64)
local rows = {}
local i = 1
while i <= #b64 do
   table.insert(rows, "('" .. string.sub(b64, i, i + 254) .. "')")
   i = i + 255
end

-- Real file size: 3 bytes per 4 Base64 characters minus padding
local pad = 0
if string.sub(b64, -2) == '==' then
   pad = 2
elseif string.sub(b64, -1) == '=' then
   pad = 1
end

data.FileName = 'inspection_photo.jpg'
data.FileSize = tostring(math.floor(#b64 / 4 * 3 - pad))
data.DocNr = ''
data.DocType = 'Uploading ' .. #rows .. ' chunks ...'

-- Table literal for the XQL placeholder #[Base64Table]#
data.Base64Table = "(('LINE')," .. table.concat(rows, ",") .. ")"

data.MySAPDocument.reloadandawait()

-- ET_RETURN is the result table of the data source
if data.MySAPDocument.count > 0 then
   data.DocType = data.MySAPDocument[0].TYPE .. ': ' .. data.MySAPDocument[0].MESSAGE
else
   data.DocType = 'No response from SAP'
end

-- Reset to an empty table so an accidental reload uploads nothing
data.Base64Table = "(('LINE'),(''))"
```

Die erste Zeile erledigt die Schwerstarbeit: `file.readbase64()` liest eine Ressource und gibt ihren Inhalt als Base64-String zurück. Die ID in den Klammern gehört zur jeweiligen Ressource, und wir müssen sie nicht nachschlagen. Im Skript-Editor öffnen wir rechts **Resources**, klappen die Ressource auf und doppelklicken auf **Read Base64**; der Designer fügt dann die Zeile mit der richtigen ID ein.

Der Rest ist Stringverarbeitung. Die Schleife schneidet den String in Stücke zu 255 Zeichen und packt jedes in `('...')`, danach fügt `table.concat()` sie zum Tabellenliteral zusammen. `reloadandawait()` führt den Aufruf aus und wartet auf die Antwort von SAP, und anschließend zeigen wir Meldungstyp und Meldungstext aus `ET_RETURN` auf dem Bildschirm an. Die letzte Zeile setzt `Base64Table` auf den sicheren Vorschlagswert zurück, über den wir oben gesprochen haben.
![Peakboard-Lua-Skript am Button UPLOAD IMAGE, das das Foto als Base64 liest, in Stücke zu 255 Zeichen teilt und neu lädt](/assets/2026-10-26/peakboard-upload-script.png)

## Ausprobieren

Wir starten die Vorschau, geben eine Materialnummer ein und tippen auf **UPLOAD IMAGE**. Nach einem Moment zeigt die Anwendung die Nummer des neuen Dokuments, die Statusmeldung von SAP, den Dateinamen und die Größe an. Unser 36 KB großes Foto ist in 193 Stücken nach SAP gereist und mit exakt 36.776 Bytes angekommen, der Größe der Originaldatei.
![Peakboard-App SAP DMS UPLOAD nach dem Upload von inspection_photo.jpg zu Material R-1340 mit neuer Dokumentnummer](/assets/2026-10-26/peakboard-upload-app-result.png)

Um das Ergebnis auf der SAP-Seite zu sehen, öffnen wir das Dokument in `CV03N` oder starten die Anwendung aus unserem [letzten Artikel](/de/sap/sap-dms/) mit derselben Materialnummer: Sie lädt das Foto herunter, das wir gerade hochgeladen haben. Die Dokumentnummer kommt im internen SAP-Format mit führenden Nullen zurück, genau wie im Download-Artikel.

## Zusammenfassung

Mit dem Download-Baustein aus dem letzten Artikel und dem Upload-Baustein aus diesem kann Peakboard das SAP DMS jetzt lesen und schreiben. Beide verwenden dasselbe Format, Base64 in Zeilen zu 255 Zeichen, sodass Dokumente ohne jede Konvertierung dazwischen in beide Richtungen wandern.

In unserem Beispiel ist das Foto eine Ressource, die Teil der Anwendung ist. An einem echten Prüfplatz würden wir das Bild eher vor Ort aufnehmen. Peakboard kann auch das Bild einer Kamera in einem Video-Control als Base64 liefern, sodass dasselbe Skript ein Foto hochladen kann, das der Prüfer gerade gemacht hat, direkt ins SAP und verknüpft mit dem richtigen Material.
