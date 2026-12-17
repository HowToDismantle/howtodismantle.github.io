---
title: "GVision-360°-KI-Kameras in Peakboard einbinden"
description: "GVision-KI-Kameras mit 360° und 720° erfassen einen ganzen Raum ohne tote Winkel. Wir zeigen ihren RTSP-Stream in Peakboard und steuern sie über ihre API."
date: 2026-08-10 00:00:00 +0200
en_url: /hardware/cameras/gvision-360-camera/
tags: hardware ai image
image: /assets/2026-08-10/title.png
image_header: /assets/2026-08-10/title.png
bg_alternative: true
read_more_links:
  - name: GVision 720°-KI-Überwachungskamera (Englisch)
    url: https://gvision-usa.com/product/720-degree-ai-surveillance-camera/
  - name: GVision 360°-KI-Überwachungskamera (Englisch)
    url: https://gvision-usa.com/product/360-degree-ai-surveillance-camera/
  - name: Scharfer Blick, schnelle Daten - Axis Q3556 und Peakboard
    url: /de/hardware/kameras/axis-q3556/
  - name: Der Bosch hat alles im Blick - Teil I - KI-Funktionen der Bosch-Sicherheitskamera in Peakboard integrieren
    url: /de/hardware/kameras/bosch-kamera-ki/
  - name: Der Bosch hat alles im Blick - Teil II - Kamerabilder und Streams in Peakboard-Anwendungen einbinden
    url: /de/hardware/kameras/kamerabild-rtsp-stream/
  - name: Artikel rund um Hardware
    url: /de/hardware/
  - name: "Video - Tag- und Nachtmodus der GVision-Kamera in nur 3 Minuten mit Peakboard (Englisch)"
    url: https://www.youtube.com/watch?v=ZW8SvywVuqk
downloads:
  - name: GVision360DegCam.pbmx
    url: /assets/2026-08-10/GVision360DegCam.pbmx
redirect_from:
  - /de/Null-tote-Winkel-null-Latenz-GVision-360-KI-Kameras-in-Peakboard-einbinden.html
permalink: /de/hardware/kameras/gvision-360-kamera/
---
GVision-KI-Kameras mit 360° und 720° setzen vier Bildsensoren zu einem Bild ohne tote Winkel zusammen und führen KI-Auswertungen direkt auf dem Gerät aus; ihr Video liefern sie über RTSP und ONVIF, alles Weitere über eine API. In diesem Artikel zeigen wir den Livestream in einem Peakboard-Video-Control und nutzen die API aus derselben Anwendung als Steuerkanal.

Die meisten Kameras in Fabriken und im Handel liefern im Grunde nur einen flachen Ausschnitt der Welt: Man richtet sie irgendwohin aus und hofft, dass hinter ihnen nichts Interessantes passiert. Die KI-Überwachungskameras von GVision mit [360°](https://gvision-usa.com/product/360-degree-ai-surveillance-camera/) und [720°](https://gvision-usa.com/product/720-degree-ai-surveillance-camera/) verfolgen den umgekehrten Ansatz: vier CMOS-Sensoren, deren Bilder in Echtzeit an den Kanten zusammengesetzt werden, eine eingebaute NPU für Inferenz direkt auf dem Gerät und ein einziges Gerät, das einen ganzen Raum (beim 720°-Modell sogar eine ganze Kugel) ohne toten Winkel abdeckt. Die Kameras streamen über RTSP und ONVIF Profile S und bieten für alles jenseits des Videos eine dokumentierte API - genau die Kombination, die wir sehen wollen, wenn wir ein industrielles Dashboard bauen. In diesem Artikel binden wir beide Hälften in Peakboard ein: den Live-Videostream als Control auf einem Bildschirm und die API als Steuerkanal, den wir aus demselben Designer-Projekt heraus bedienen.

## Den RTSP-Stream auf den Bildschirm holen

Der einfachste Teil ist das Livebild. Peakboard bringt von Haus aus ein Video-Control mit. Wir ziehen es auf den Bildschirm, lassen es auf die RTSP-URL der Kamera zeigen, und fertig. Die GVision stellt ihren zusammengesetzten Panoramastream per RTSP nach der Konvention von ONVIF Profile S bereit; die Eigenschaft am Control sieht dann etwa so aus: `rtsp://<camera-ip>/<stream-path>`. Sobald wir das Projekt speichern, erscheint das vollständige 360°-Bild in nativer Bildrate im Control, und ab da verhält es sich wie jede andere Peakboard-Fläche: Wir können Markierungen, Overlays oder interaktive Zonen darüberlegen.

![Peakboard Designer mit Video-Control, Typ Stream und RTSP-URL auf dem Screen GVision Camera Demo mit Umschalter Night Mode](/assets/2026-08-10/peakboard-designer-video-control-rtsp-stream.png)

## Die Kamera über die ONVIF-API steuern

Ein Livebild ist nur die halbe Geschichte; die andere Hälfte ist, der Kamera auch etwas zu sagen. Die GVision spricht ONVIF über SOAP, und genau das brauchen wir, um Einstellungen wie Bildprofil, Helligkeit, Kontrast oder, in unserem Beispiel, das Tag-/Nachtprofil zu ändern, ohne Peakboard zu verlassen. Wir bauen den SOAP-Umschlag als einfachen XML-String, schicken ihn per POST an den Endpunkt `/onvif/Imaging` der Kamera, mit dem Header `Content-Type: application/soap+xml`, und lesen den HTTP-Status zurück, um zu bestätigen, dass der Aufruf angekommen ist.

![Peakboard-Skript am Checked-Event des Night-Mode-Schalters, das einen ONVIF-SOAP-Umschlag SetImagingSettings aufbaut](/assets/2026-08-10/peakboard-onvif-soap-envelope.png)

Im Projekt hängen wir das an ein Lua-Skript im `Checked`-Event eines Toggles: Wird der Toggle eingeschaltet, schickt er das Nachtprofil an die Kamera, und das `Unchecked`-Event führt die gespiegelte Version mit den Tageswerten aus. Der folgende Code ist der vollständige Zweig für den Nachtmodus, einschließlich der genauen Bildwerte, bei denen wir für unsere Testkamera gelandet sind:

```lua
-- NIGHT mode  -> put this on the toggle's Checked event
local b = ""
b = b .. '<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope" xmlns:tt="http://www.onvif.org/ver10/schema">'
b = b .. '<s:Body xmlns:timg="http://www.onvif.org/ver20/imaging/wsdl">'
b = b .. '<timg:SetImagingSettings>'
b = b .. '<timg:VideoSourceToken>video_src_0</timg:VideoSourceToken>'
b = b .. '<timg:ImagingSettings>'
b = b .. '<tt:Brightness>12</tt:Brightness>'
b = b .. '<tt:ColorSaturation>1</tt:ColorSaturation>'
b = b .. '<tt:Contrast>150</tt:Contrast>'
b = b .. '<tt:Sharpness>4</tt:Sharpness>'
b = b .. '</timg:ImagingSettings>'
b = b .. '<timg:ForcePersistence>true</timg:ForcePersistence>'
b = b .. '</timg:SetImagingSettings></s:Body></s:Envelope>'
local headers = { { name = 'Content-Type', value = 'application/soap+xml' } }
local r = http.post('http://10.1.10.221/onvif/Imaging', headers, b)
runtime.shownotification('Night mode HTTP ' .. r.status .. '  ' .. (r.error or ''))
```

Der `VideoSourceToken` `video_src_0` und die IP-Adresse `10.1.10.221` müssen durch die Werte der jeweiligen Kamera ersetzt werden; alles andere entspricht direkt der Spezifikation des ONVIF-Imaging-Service. `ForcePersistence=true` sorgt dafür, dass die Änderung einen Neustart übersteht. Der Zweig für den Tagmodus liegt im `Unchecked`-Event und ist exakt derselbe Umschlag, nur mit den Einstellwerten für den Tag.

## Fazit

Das Ergebnis ist ein einziger Peakboard-Bildschirm, der das zusammengesetzte 360°-Bild live zeigt, mit einem Toggle in der Ecke, der die Kamera bei Bedarf zwischen Tag- und Nachtprofil umschaltet.

![Die fertige Peakboard-Anwendung mit dem Panoramastream der GVision und dem Toggle für Tag- und Nachtmodus](/assets/2026-08-10/peakboard-application-gvision-stream-with-day-night-toggle.png)

Zwei Integrationspunkte, zwei Seiten der Kamera abgedeckt: RTSP für das Livebild und ONVIF-SOAP als Steuerkanal. Ab hier folgt die übliche Peakboard-Komposition: Alarme, die an Kameraereignisse gekoppelt sind, KPI-Kacheln über dem Video, eine Ansicht mit Reitern über mehrere Kameras hinweg - alles, ohne den Designer zu verlassen.
