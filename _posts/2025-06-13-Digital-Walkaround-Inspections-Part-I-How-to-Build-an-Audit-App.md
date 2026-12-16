---
layout: post
title: "Digital Walk-Around Inspections Part I - How to Build an Auditing App"
seo_title: "Building an audit app with Peakboard, part 1: architecture"
description: "Part 1 of building an audit app with Peakboard: we explain how a digital walk-around works and design the tables for audit definitions and audit results."
date: 2025-06-13 03:00:00 +0200
tags: bestpractice usecase
image: /assets/2025-06-13/title.png
image_landscape: /assets/2025-06-13/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Digital Walkaround Inspections Part II - How to Build an Auditing App
    url: /basics/audit-app/part-2/
downloads:
  - name: MyAudit.pbmx
    url: /assets/2025-06-13/MyAudit.pbmx
redirect_from:
  - /Digital-Walkaround-Inspections-Part-I-How-to-Build-an-Audit-App.html
permalink: /basics/audit-app/part-1/
---
An audit app replaces paper checklists for walk-around inspections: templates define the steps of an audit, and each run stores its results step by step. In this first part of our series, we explain how such an audit works with a CNC machine example and design the tables for audit definitions and audit data. In [part 2](/basics/audit-app/part-2/), we build the app itself.

This article is the first part of our two-part series on how to build an auditing app with Peakboard. In this article, we explain the architecture of an auditing app, including how the audit definition and audit data tables work.

In [the second part](/basics/audit-app/part-2/) of this series, we discuss how to build and operate an auditing app.

Note that the examples we use in these articles are simple and may not satisfy all the requirements of a real-world audit and visual walk-around. But the basic process is the same, and you can easily customize the auditing app to suit your needs.

## What does an audit look like?

This is what an audit, or "digital walk-around," looks like:

1. The user opens an auditing app on their tablet.
1. The app presents the user with a list of possible audits.
1. The user selects the audit they wish to perform.
1. The app gives the user step-by-step instructions for how to perform the audit. For each step:
    1. The user follows the instructions for that step.
    1. If the step requires information from the user, the user enters that information into the app.
    1. The user marks the step as done.
    1. The user moves on to the next step.
5. The audit is finished. The app saves the results into a document and persists them.

## Example audit

The following is an example of an audit. It tells the user how to perform a safety check for a CNC machine. Steps 4 and 5 require the user to enter information into the app.

1. Welcome the user and explain the purpose of the audit.
![Peakboard audit app welcome step of the CNC safety audit ISO 45001 with intro text, CNC machine photo and Mark as done button](/assets/2025-06-13/AuditStep1.png)

2. Tell the user to inspect both emergency stops.
![Peakboard audit app step Emergeny stop asking if both emergency stop switches work, both circled on the CNC photo](/assets/2025-06-13/AuditStep2.png)

3. Tell the user to test the safety door to make sure it works properly.
![Peakboard audit app step Safety door asking if the door is intact and locks correctly, with the door framed on the CNC photo](/assets/2025-06-13/AuditStep3.png)

4. Tell the user to visually inspect the milling head, and record their observations in the app.
![Peakboard audit app step Milling head with a text field reading No unnormal things found next to a milling spindle photo](/assets/2025-06-13/AuditStep4.png)

5. Tell the user the inspect the lubricant canister, and record the amount of remaining lubricant in the app.
![Peakboard audit app step Lubricant canister with radio buttons above 50 %, below 50 % and Almost empty, the last selected](/assets/2025-06-13/AuditStep5.png)

## How to define audits

Audits are defined by two tables: `AuditTemplateHeader` and `AuditTemplateItem`. These tables specify the structure and content of every audit.

In our example, we used Peakboard Hub to store these tables. But you can any storage solution that is supported by Peakboard.

### The `AuditTemplateHeader` table
The `AuditTemplateHeader` table is a list of all the audits. It contains one row for each audit. Each row has two columns:


| Column | Description |
| - | - |
| `Name` | The name of the audit.
| `Description` | A short description of the audit.

![Peakboard Hub list AuditTemplateHeader with columns Name and Description and four audits such as WMC01, DEKO-944 and CNCSA1](/assets/2025-06-13/010.png)


### The `AuditTemplateItem` table

The `AuditTemplateItem` table defines the steps of all the audits. Each row represents a single step in an audit. The following is an overview of all the columns in this table.

![Peakboard Hub list AuditTemplateItem filtered to CNCSA1 with StepNo, Layout FT01, ENTRY01 or CHOICE01 and Var01 to Var05](/assets/2025-06-13/020.png)

#### Audit name
`AuditName` specifies the audit that the step belongs to. Remember that the `AuditTemplateItem` table contains the steps for *all* the audits. This column tells Peakboard which steps belong to which audits.

The `AuditName` column must match the `Name` column of the corresponding audit in the `AuditTemplateHeader` table. Notice that `CNCSA1` also appears in our example `AuditTemplateHeader`  table.

#### Step number
`StepNo` specifies the number of the step. So the first step has `StepNo` 0, the second step has `StepNo` 1, etc. This column tells Peakboard how to order the steps of each audit.

#### Layout
`Layout` specifies the visual layout of the step. Our example CNC safety audit from before uses three different layouts:

| Layout | Description |
| - | - |
`FT01` | Text and an image. The user can only mark this step as done. No other input is possible.
`ENTRY01` | Text and an image *plus* a text field.  The text field lets the user enter whatever text input they want.
`CHOICE01` | Text and an image *plus* a three-option multiple choice form. The form lets the user select one of three pre-determined options.

#### Variables
The columns `Var01` to `Var05` are variable columns that specify the data for each step. Here's an explanation of how they work.

For every layout:
* `Var01` is the title of the step.
* `Var02` is the text instructions of the step.

If the layout is `FT01` or `ENTRY01`:
* `Var03` is the URL of an image that appears in the step.

If the layout is `CHOICE01`:
* `Var03`, `Var04`, and `Var05` are the three multiple choice options.

It's important to understand how the layout and variables work, because they are central to our data structure.

The three layouts mentioned above are what our example uses. But in the real world, you might use other layouts, or more layouts. It's even possible to use 10 or 15 variables, if necessary. It all depends on your specific use case.

## Audit data storage
When an audit is performed, the data for that audit run is stored in two tables: `AuditHeader` and `AuditItem`. These tables store the data for every audit run.

### The `AuditHeader` table

The `AuditHeader` table is a list of every audit run. It contains one row for each audit run.

![Peakboard Hub list AuditHeader with columns TS, Name and State, showing audit runs of WMC02, WMC01 and DEKO-944 in state A](/assets/2025-06-13/030.png)

Here's an overview of the columns:

| Column | Description |
| - | - |
| `TS` | A time stamp of when the audit was started. This column is the table's primary key.
| `Name` | The name of the audit. This matches the name used in the audit definition tables (e.g. CNCSA1 for our CNC safety audit).
| `State` | The completion status of the audit. This is either `A` for active, or `D` for done. This column is automatically set to `D` when each of the audit's individual steps have a `State` of `D` (in the `AuditItem` table).

### The `AuditItem` table

The `AuditItem` table is a list of every step in every audit run. It contains one row for each step, for each audit run.

![Peakboard Hub list AuditItem with five done steps of one audit run, with TSDone, Input01 to Input05, Var columns and Layout](/assets/2025-06-13/040.png)

Here's an overview of the columns:

| Column | Description |
| - | - |
| `TS` | The time stamp of the audit run that this step belongs to. This is a foreign key that connects to the `AuditHeader` table.
| `StepNo` | The step number of this step. This matches the `StepNo` column of the step's definition, in the `AuditTemplateItem` table.
| `State` | The completion status of this step. This is either `A` for active, or `D` for done.
| `TSDone` | The time stamp of when this step was completed (the time when `State` was set to `D`).
| `Input01` to `Input05` | Columns that store user-submitted data.
| `Var01` to `Var05` | Columns that match the `Var01` to `Var05` columns of the step's definition, in the `AuditTemplateItem` table.
| `Layout` | The layout of this step. This matches the `Layout` column of the step's definition, in the `AuditTemplateItem` table.

## Conclusion

To build an audit application, you need to understand the architecture of the underlying data structure: both the audit definition and audit data tables. That's what we discussed in this article. In [the second part](/basics/audit-app/part-2/) of this two-part series, we will explain how to build the actual application and run the audit.