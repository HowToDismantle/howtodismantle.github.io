---
layout: post
title: "Stop Repeating Yourself - How Custom Components Save Hours of Design"
seo_title: "Custom components in Peakboard for reusable UI elements"
description: "Custom components in Peakboard turn a UI element into one master with many instances. We build a KPI tile and a header menu that change in one place."
date: 2026-06-22 00:00:00 +0200
tags: ui
image: /assets/2026-06-22/title.png
image_header: /assets/2026-06-22/title.png
bg_alternative: true
read_more_links:
  - name: Peakboard 4.3 - Optimized, Refined, and Ready for Scale
    url: /administration/releases/peakboard-4-3/
  - name: Peakboard UI Hacks - Next Level Custom Dialogs
    url: /ui-design/custom-dialogs/
  - name: Infinite Precision - Engineering High-End UI with Parameterized Data Flows and Nested Styled Lists
    url: /ui-design/nested-styled-lists/
  - name: More articles around UI topics
    url: /ui-design/
downloads:
  - name: MyReuseableComponents.pbmx
    url: /assets/2026-06-22/MyReuseableComponents.pbmx
  - name: ReuseableMenuComponent.pbmx
    url: /assets/2026-06-22/ReuseableMenuComponent.pbmx
redirect_from:
  - /Stop-Repeating-Yourself-How-Custom-Components-Save-Hours-of-Design.html
permalink: /ui-design/custom-components/
---
Custom components, introduced in [Peakboard 4.3](/administration/releases/peakboard-4-3/), follow the DRY principle: a UI element is built once as a master, placed as instances on many screens and changed in one place. In this article, we build a KPI tile as a component, use it across screens and add a second example, a header menu. Company-wide design rules are covered in our [enterprise template](/administration/enterprise-template/) article.

Every Peakboard developer has lived through this scene. We build a clean KPI tile, polish the typography, get the border radius just right, then copy and paste it onto four more screens. A week later somebody asks for a 2px tighter shadow, and we are back in the Designer at midnight, hunting down all the copies one by one. Software engineers have had a name for this anti-pattern for thirty years - DRY, "Don't Repeat Yourself" - and the Peakboard answer is [Custom Components](https://help.peakboard.com/controls/Basics/en-components.html): one master, many instances, one place to edit. Let's build one.

For the example we reuse the data backend from our [LoRaWAN article](/hardware/lorawan-the-things-network/) - a Dragino LHT65SE3 sensor pushing temperature and humidity readings into Peakboard via The Things Network and MQTT. The finished Peakboard project is attached as a download (`MyReuseableComponents.pbmx`), so we can open it in the Designer and follow along, or jump ahead and reverse-engineer it.

## Building our own component

In our example we build a small KPI tile component. It holds five controls: an icon, a caption, the value itself, a unit field, and a rectangle sitting behind everything else as the background. With all five selected, a right-click opens the context menu with the **Create component** entry.

![Peakboard Designer context menu on a selected External Temp. tile with Create component, shortcut Ctrl+Q, under the cursor](/assets/2026-06-22/peakboard-designer-create-component-context-menu.png)

So far it behaves like a normal group of controls. The difference shows up after we give the component a name in the dialog that follows.

![Peakboard Designer Create Component dialog with Component Name ValueTile, blue color #FF2196F3 and the OK and Cancel buttons](/assets/2026-06-22/peakboard-designer-create-component-naming-dialog.png)

From that moment the component lives in the control pane on the left, ready to be dropped onto any screen in the project like any built-in control.

![Peakboard Designer toolbar with the new Components tab showing the ValueTile custom component icon and its tooltip on hover](/assets/2026-06-22/peakboard-designer-control-pane-with-new-component.png)

## Using the component

Once the component exists, we drag and drop it onto a screen like any other control. It lands as a complete copy of the master and behaves, at first glance, like a normal group of controls. The interesting part is that we can still pick individual controls inside an instance and override their properties locally. In our example we click into the value control of one tile and rebind it to a different sensor reading, and we do the same for the icon, the caption, the colours, and anything else that should differ from the master.

![Peakboard Designer ValueTile instance on the Temperature Sensor Dashboard with a Battery tile bound to BatV, value 3.151 V](/assets/2026-06-22/peakboard-designer-component-instances-with-property-overrides.png)

Any property we explicitly touch on an instance becomes a local override and stays the way we set it. Everything we leave alone continues to follow the master. The payoff lands the moment we go back and edit the master: every slave inherits the change automatically, except for the properties we have already overridden. Local edits stick; the rest stays in sync.

## A second example: the header menu

For a second example we build a typical header menu - a navigation strip that should look identical on every screen of the project, except for a small visual hint of which page we are currently on. The full project is attached as `ReuseableMenuComponent.pbmx`. On the overview screen we lay out the menu row and turn the whole thing into a component.

![Peakboard Designer HeaderMenu component with Overview, Orders, Machines and Announcements above the Production KPI Overview](/assets/2026-06-22/peakboard-designer-header-menu-master-component.png)

On every other screen we drop the same component in place. The layout, fonts and base colours are inherited from the master and stay in lockstep automatically. The one thing each screen needs to differ on is the active page indicator. On the orders screen we override the colour of the **Order** entry to orange so the operator can see at a glance which page they are looking at. The override is local; the master keeps its original colour, and every screen that has not been overridden stays in sync.

![Peakboard Designer HeaderMenu instance on the Production Orders screen, Orders button background overridden to #FFFF9D7A](/assets/2026-06-22/peakboard-designer-header-menu-instance-with-order-highlighted.png)

## Conclusion

Custom Components take the most repetitive part of UI work - keeping a dozen screens visually consistent - and turn it into a one-time problem. We design the master, drop instances where we need them, and let local overrides handle the small differences that always crop up. Six months later, when a brand colour changes or a corner radius gets revisited, we edit the master and every screen updates at once. Which is, of course, exactly the point of not repeating ourselves.


