---
layout: post
title: "From Folder to Fame - How Hub Files Became a Dynamic Bulletin Board"
seo_title: "A dynamic PDF bulletin board built from Peakboard Hub files"
description: "Since Peakboard 4.1, the Hub files data source loads files from Peakboard Hub. We build a bulletin board app that shows the PDFs of a Hub folder."
date: 2025-11-27 00:00:00 +0000
tags: peakboardhub usecase
image: /assets/2025-11-27/title.png
image_header: /assets/2025-11-27/title.png
bg_alternative: true
read_more_links:
  - name: Bulletin board app template
    url: https://templates.peakboard.com/Company_Information_PDF/en
redirect_from:
  - /From-Folder-to-Fame-How-Hub-Files-Became-a-Dynamic-Infoboard.html
permalink: /peakboard-hub/hub-files/bulletin-board/
---
Since Peakboard 4.1, the Hub files data source lets an application load documents straight from the file management of Peakboard Hub, so new PDFs appear on the screen as soon as they are uploaded. In this article, we build a dynamic bulletin board that lists the PDFs of a Hub folder and opens the one the user taps. More articles are in our [Hub files](/peakboard-hub/hub-files/) folder.

Many people have been using Peakboard Hub as a file management system. And with [Peakboard version 4.1](/administration/releases/peakboard-4-1/), you can now use Hub files directly in your Peakboard applications, with the new *Hub files data source*. This opens the door to a wide array of exciting possibilities!

In today's article, we're going to explain how to use the new Hub files data source. We'll build a dynamic bulletin board application that lets the user view informational PDFs.

If you want to follow along, you can download the official Peakboard [bulletin board application template](https://templates.peakboard.com/Company_Information_PDF/en).

## Add the PDFs to Peakboard Hub

The first step is to upload our informational PDFs to Peakboard Hub. So, we open Peakboard Hub and click on the *Files* tab. Then, we create a new folder for our bulletin board PDFs:
```
Template_Company_Information_PDF/
```

Next, we create sub-folders inside `Template_Company_Information_PDF/`, in order to group our PDFs by category. This makes everything more organized, and it also lets our Peakboard app see which category each PDF belongs to.

For our demo app, we have three categories of PDFs:
* General announcements
* Lunch menus
* Shift schedules

So, we create one sub-folder for each PDF category:
```
Template_Company_Information_PDF/
├── Announcements/
├── Lunch/
└── Shifts/
```

### Another language

Now, suppose that we work in a bilingual workplace and all our PDFs have a German version too. We want to store the German PDFs in Peakboard Hub as well, so that our bulletin board app can access them. So, we add a German sub-folder for each PDF category:

```
Template_Company_Information_PDF/
├── Announcements/
├── Lunch/
├── Shifts/
├── Ankuendigungen/
├── Kantinenplan/
└── Schichtplan/
```

However, for simplicity, we won't actually use the German PDFs in our demo app.

### Add the PDFs

Now, we add all our PDFs into the appropriate sub-folders:
![Peakboard Hub Files page with Template_Company_Information_PDF sub-folders and three PDF files in the Announcements folder](/assets/2025-11-27/peakboard-hub-category-folder-structure.png)

We try to name our PDFs like this:
```
YYYY_MM_TITLE.pdf
```
That way, our app can figure out the date and title of each PDF by reading the file name.

## Create the Peakboard app

Now, let's create the Peakboard app.

### Add a Hub files data source
First, we add a Hub files data source. We set the data source's *Path* to the main PDF folder that we created in Peakboard Hub, `Template_Company_Information_PDF/`. Then, we enable *Check subfolders*, so that the data source includes all our sub-folders, where the PDFs are actually stored.

![Peakboard Hub files data source Hub_PDF_Files with path /Template_Company_Information_PDF, Check subfolders and a PDF preview](/assets/2025-11-27/peakboard-hub-files-data-source.png)


### Add a data flow

Next, we create a data flow to process the data source's output. We use the data flow to clean up the data, sort the rows, and get the titles. Here's what the finished data flow looks like:

![Peakboard dataflow DF_PDF_Files with Filter, Sort, Remove columns, Add column, Update column and Replace column text steps](/assets/2025-11-27/peakboard-data-flow-cleanup.png)

The first few steps of the flow are pretty basic. ([Download the template](https://templates.peakboard.com/Company_Information_PDF/en) to see how they work.) So, let's skip to the step where we get the PDF's title from the file name.

#### Get the title

In the *Update column* step, we get the title from the file name and put it in the `Name` column. For example, we get `My Announcement` from the file name `2025-05-MyAnnouncement.pdf` file. We do this by trimming the start and end of the file name to remove the date (`2025-05-`) and file extension (`.pdf`).  Note that we use an `if` block to see if the file name actually has a date at the start. If it has no date, then we only need to remove the file extension.

![Peakboard Update column step for Name with an if block that trims the date prefix and the .pdf extension from the file name](/assets/2025-11-27/peakboard-update-column-extract-month.png)


This results in nice, human-readable titles:

![Peakboard dataflow preview after Replace column text with readable names like Lunch Week 22 and Christmas Charity Event](/assets/2025-11-27/peakboard-human-readable-file-names.png)

#### Add category data flows

Nested under the main data flow, we add an additional data flow for each PDF category. These data flows filter the output of the main data flow and return only the files for their respective category. For example, in our lunch data flow, we filter for rows where the `Path` column equals `Lunch`.

![Peakboard dataflow DF_Lunch with an advanced filter where Path contains Lunch, the preview listing Lunch Week 22 to 25](/assets/2025-11-27/peakboard-lunch-data-flow-filter.png)

## Build the dashboard

Now, let's build the application dashboard.

In the left pane of the dashboard, we add three styled lists to show the available PDFs for each category---one styled list per category. We set the data sources for the styled lists to the category data flows we made.

In the right pane of our dashboard, we add a PDF control to display the PDF that the user selects. We set the default PDF to `placeholder.pdf`, which is an empty PDF file that we added to our main directory. That way, nothing appears by default.

![Peakboard Designer canvas with a Company News sidebar for Shift plan, Lunch and Announcements and an empty PDF area](/assets/2025-11-27/peakboard-infoboard-layout-preview.png)

## Handle the styled list tapped events

Finally, we need to handle the tapped events of our styled lists. We want to display the PDF that the user clicked on. To do this, we open the template editor for each styled list and add a script that updates the PDF control to show the PDF that the user selected.

We also store the index of the document ID. That way, we can change the color of the PDF title to indicate that the user selected it. This is optional, but it's a nice quality-of-life improvement.

![Peakboard Tapped script of a template button setting the PDF_Viewer source, VarS_Selected_DocumentID and VarN_Current_Index](/assets/2025-11-27/peakboard-tapped-event-conditional-formatting.png)

## Result

When building Peakboard apps that use Hub files, remember to name the Hub files according to some consistent pattern. This lets the app read metadata directly from the file name. It also significantly reduces the complexity in maintaining the files.

Here's what the final app looks like:
![Animated Peakboard infoboard Company News switching between shift, lunch and announcement PDFs such as Works Council Election](/assets/2025-11-27/result.gif)
