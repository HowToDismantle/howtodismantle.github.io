---
layout: post
title: "Rail or Hamburger - Building a Navigation Menu in Peakboard"
seo_title: "Navigation menu in Peakboard: rail and hamburger"
description: "The new Peakboard navigation menu as a rail or a hamburger: one item per screen, badges from variables, action items and a free sample for download."
date: 2023-03-01 00:00:00 +0000
tags: ui
image: /assets/2027-01-11/title.jpg
image_header: /assets/2027-01-11/title.jpg
bg_alternative: true
read_more_links:
  - name: UI-related articles
    url: /ui-design/
  - name: Folders All the Way Down - Building a Safety Instruction Browser with the Hierarchy Control
    url: /peakboard-hub/hub-files/hierarchy-control/
downloads:
  - name: NavigationMenuExpander.pbmx (rail on the left)
    url: /assets/2027-01-11/NavigationMenuExpander.pbmx
  - name: NavigationMenuHamburger.pbmx (hamburger button)
    url: /assets/2027-01-11/NavigationMenuHamburger.pbmx
permalink: /ui-design/navigation-menu/
faq:
  - q: What is the difference between the Expander and the Hamburger menu type?
    a: "The Expander is a slim rail that is always visible and shows one icon per item. A tap opens it to its full width with the labels. The Hamburger shows only one button, and the whole menu slides in when the button is tapped. The Expander suits boards with many screen changes, the Hamburger suits boards where every pixel counts."
  - q: Do we have to create a menu item for every screen?
    a: "No. The navigation menu creates an item for every screen of the project on its own, and each of these items already has a Change screen block in its Tapped script. We only add icons, labels and badges, and we can add our own items for actions that do not change the screen."
  - q: How do badges work in the navigation menu?
    a: "Each menu item has a badge source that we bind to a variable or a data value. The badge shows the number and hides itself when the value is 0 or empty. In the Hamburger type, the menu button shows the total of all badges, so operators see that something is waiting without opening the menu."
  - q: Can we open or close the navigation menu from a script?
    a: "Yes. When Used in scripting is checked, the menu has an IsOpen property. A script like screens['Overview'].NavigationMenu.IsOpen = true opens it, and false closes it again."
  - q: Does the navigation menu support submenus or a horizontal menu bar?
    a: "No. The navigation menu is a vertical list on the left or right side of the screen, without nested submenus. The third menu type, the context menu, opens a small list at a button and is covered in a separate article."
---
Peakboard has a new navigation menu control that turns a project with several screens into an app with a real menu, either as a slim rail at the side of the screen or as a hamburger button. In this article we build both variants with the same production dashboard, look at the Edit menu items dialog, add badges from variables and an item that runs a script instead of changing the screen. Both sample projects are available for download at the end.

**Key takeaways**

- The navigation menu has two classic menu types: the **Expander**, a rail that is always visible, and the **Hamburger**, a single button that opens the menu.
- Every screen of the project gets a menu item on its own, and each item already holds a **Change screen** block in its Tapped script.
- **Badges** come from a variable or data value and hide themselves at 0. The hamburger button shows the total of all badges.
- An item can also run a **custom script** instead of changing the screen, for example to call a supervisor.
- The menu always highlights the item of the current screen, and a script can open or close it with `IsOpen`.

Until now, multi-screen projects usually had a row of buttons on every screen, each with a script that changes the screen. That works, but every new screen means touching every other screen, and it is easy to forget one. The navigation menu takes this work away: we place one control, and it knows the screens of the project.

The third menu type of the control, the **context menu** that opens a small list at a button, is not part of this article. It gets its own article.

## The sample: a line dashboard with four screens

Our sample is a dashboard for a production line with four screens: an **Overview** with KPIs and the current order, a list of **Production orders**, open **Quality** alerts and due **Maintenance** tasks. Three variables hold the number of open orders, quality alerts and due maintenance tasks, and a fourth variable holds the text in the status bar at the bottom of every screen.

We build the dashboard twice, once with each menu type. The content of the screens is the same, only the menu and the header are different.

## Menu type Expander: the rail

The Expander is a narrow bar at the side of the screen. In the closed state it shows the menu button and one icon per menu item. Badges sit on the icons, and the item of the current screen is highlighted.

![Peakboard runtime with the closed navigation menu rail showing icons and red badges on the left of a production dashboard](/assets/2027-01-11/runtime-rail-closed.png)

A tap on the menu button opens the rail to its expanded width, and the labels appear next to the icons. The menu opens as an overlay over the screen, so the content of the screen does not move. A tap on an item or anywhere next to the menu closes it again.

![Peakboard runtime with the opened navigation menu rail listing Overview, Production orders, Quality and Call supervisor](/assets/2027-01-11/runtime-rail-open.png)

In the Designer, the menu is in the toolbox under **Others** as **Navigation menu**. We place it on the first screen and set its size: for the Expander the width is the width of the closed rail (104 pixels in our sample), and the height is the height of the rail. Our rail starts below a thin header bar at the top, so it is 1008 pixels high.

![Peakboard Designer with the selected navigation menu and its properties Menu type, Position, Expanded width and styles](/assets/2027-01-11/designer-menu-properties.png)

The most important properties in the **Navigation menu** section are:

- **Menu type**: Expander or Hamburger.
- **Position**: Left or Right. This is the side the menu opens to.
- **Expanded width**: the width of the open menu. We use 320 pixels, which is enough for "Production orders" plus a badge.

The **Appearance** section controls the look: the background of the menu and of the selected item, a font for normal items and one for the selected item, the height of each item, the corner radius, the icon size, and the color and font of the badges. In our sample, the menu background is a bit lighter than the screen background, and the selected item gets a dark blue, so the current screen is easy to spot.

## Menu type Hamburger: the button

The Hamburger shows only a single button in the closed state. It is the better choice when the screen needs all its width for content, for example a big table or a machine picture. In our sample the button sits in the header bar in front of the screen title.

The button has a nice detail: it shows the **total of all badges**. Our sample has 4 open orders, 2 quality alerts and 1 due maintenance task, so the button shows a 7. The operator sees that something is waiting without opening the menu.

![Peakboard runtime with a hamburger menu button in the header bar that shows the badge total 7 above a production dashboard](/assets/2027-01-11/runtime-hamburger-closed.png)

A tap on the button opens the menu as a drawer. The button turns into a close button, and the menu items slide in with their labels and badges.

![Peakboard runtime with the opened hamburger drawer menu, the close button on top and the five menu items with badges below](/assets/2027-01-11/runtime-hamburger-open.png)

One thing to know when placing the Hamburger: the drawer opens to the **height of the control**. So the control is as wide as the button (72 pixels in our sample) but almost as high as the screen. In the closed state, only the button is visible.

## The Edit menu items dialog

A double-click on the menu, or the **Edit menu items** button in the properties, opens the dialog for the menu items. On the left are the **menu icon** of the menu button and the list of **menu items**. We can drag the items to change their order and add new items with the plus button. On the right we set up the selected item.

![Peakboard Edit menu items dialog with the Production orders item, navigation target Orders, two icons and the badge source](/assets/2027-01-11/edit-menu-items-dialog.png)

For each item, we set:

- **Item label**: the text in the open menu. It can be bound to a variable, for example for a multi-language project.
- **Navigate to / Action**: the screen this item opens, or a custom script.
- **Icon** and **Selected icon**: the icon in the normal state and in the selected state. Our selected icons use the same symbol in a brighter color.
- **Badge source**: a variable or data value that delivers the number for the badge.
- **Conditional formatting**: as with other controls, to change the look of an item based on data.

### One item per screen, without any work

When we place the menu, it already has an item for every screen of the project, and every new screen gets its own item. The label is the screen name, and the **Tapped** script of the item holds a **Change screen** block that opens exactly this screen. If we pick another screen in the **Navigate to / Action** list, the block in the script follows.

![Peakboard building block editor with the Tapped script of a menu item that holds the block show screen with title Overview](/assets/2027-01-11/tapped-change-screen-block.png)

In our sample we only renamed one item: the screen is called **Orders**, but in the menu it says **Production orders**.

### Badges from variables

The badge source of the **Production orders** item is the variable `OpenOrders`. As soon as the variable changes, the badge changes too. When the value is 0 or empty, the badge disappears, so there is no grey "0" in the menu that nobody needs. In a real project, the variable would be filled from the ERP system or from a data source with the order list.

### An item that runs a script

Not every menu item has to change the screen. Our last item, **Call supervisor**, uses **Custom script** in the **Navigate to / Action** list. Its Tapped script sets the status text:

```lua
data.StatusText = 'Supervisor called from Line 4 - help is on the way.'
```

In a real project, this is the place to send a message to Teams, write a record to a database or switch a stack light. Such an action item has no screen, so it is never highlighted, and the menu stays on the current screen.

![Peakboard Edit menu items dialog with the Call supervisor item that uses Custom script instead of a screen as its action](/assets/2027-01-11/edit-menu-items-action.png)

Here is the result after tapping **Call supervisor** and then **Production orders**: the Orders screen is open, its item is highlighted in the rail, and the status bar shows the message from the script.

![Peakboard runtime with the Orders screen, the Production orders item highlighted and the supervisor message in the status bar](/assets/2027-01-11/runtime-orders-action.png)

## Opening the menu from a script

When **Used in scripting** is checked, we can open and close the menu from any script. The menu is addressed through the screen it is placed on:

```lua
screens['Overview'].NavigationMenu.IsOpen = true
```

This is useful, for example, to open the menu after a timeout so the operator sees where to go next, or to close it from a button inside the screen.

## Tips for a good menu

- **Place the menu on every screen in the same spot.** The easiest way is to build the first screen completely and copy the menu to the other screens. The highlighted item then always matches the screen.
- **Leave room for the closed rail.** The Expander overlays the screen when open, but the closed rail needs its own space on the left or right.
- **Keep the labels short.** Two words fit well at 320 pixels. For longer labels, increase the expanded width.
- **Use badges sparingly.** A badge should mean "there is something to do". If every item has a badge all the time, nobody looks at them any more.
- **Make action items look different.** Our Call supervisor item uses an orange icon, so it is clear that it does something instead of opening a screen.

## Conclusion

With the navigation menu, a project with several screens gets a proper app menu in a few minutes. The menu knows the screens of the project, highlights the current one and fills itself with Change screen blocks, so we only spend time on icons, labels and badges. Whether we use the always-visible rail or the space-saving hamburger depends on the board, and switching between them is a single property. Both sample projects are in the downloads below, and the context menu follows in a separate article.
