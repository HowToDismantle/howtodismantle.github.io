---
layout: post
title: "Use Conditional Formatting with icons for machine states - no scripts, no code"
seo_title: "Conditional formatting with icons for machine states"
description: "Conditional formatting shows machine states in Peakboard without scripts. We switch the icon and color of an icon control based on a RUN or STOP state column."
date: 2023-05-08 12:00:00 +0200
tags: basics
image: /assets/2023-05-08/title.png
redirect_from:
  - /Use-Conditional-Formatting-with-icons-for-machine-states-no-script-no-code.html
permalink: /basics/conditional-formatting/
---
Conditional formatting changes how a control looks based on data, so a Peakboard icon control can show a machine's RUN or STOP state with a matching icon and color without a single line of script. In this article, we set up such a rule on a state column. Collecting and storing the states is shown in our article on [machine states in SQL Server](/data-integration/sql-server/machine-states/).

We saw in another [article]({% post_url 2023-05-01-Best-Practice-Store-machine-states-in-SQL-Server-and-build-data-historian %}) how we can collect, store, and monitor the state of an artefact (machine, person, etc.) with a SQL Server database. But of course, the goal is to give the end user clear and useful information about that state. So, this article explains a very simple, yet best practice pattern, for how to visualize a state without the use of any scripts. We do this with Conditional Formatting (CF).

Please keep in mind what the basic data looks like. We have one row per machine, and we have a column called `State`, which represents the current state. `State` is either `RUN` or  `STOP`.

![Peakboard Edit SQL server data dialog for MyMachines with preview columns MachineName and State showing RUN and STOP values](/assets/2023-05-08/010.png)

What we want to do now is to visualize these two states by using the icon control.
The initial state of this icon control should be a gray circle (no data available), as shown in the screenshot. Please use the search bar, and the color picker, to define the gray circle.

![Peakboard Designer Select icon dialog searching for circle with gray Color 1 and Color 2 for the machine icon control](/assets/2023-05-08/020.png)

To switch this circle automatically to the actual state of the machine, we apply Conditional Formatting. The CF pane can be accessed by clicking on the CF button in the property grid.

![Peakboard Designer property grid of the icon control with the Conditional formatting button and 2 rules applied highlighted](/assets/2023-05-08/030.png)

The basic idea behind CF is to apply a set of rules. There can be an unlimited number of rules. Every time the state changes, Peakboard walks through all of the rules (starting from the top), checking the condition, and running the action if the condition is true.

A rule is made up of two parts. First, there's the condition under which the rule should be run (e.g. "If the column `State` at row 0 of the `MyMachines` data source equals `RUN`"). Then, there is the action that should be run if the condition is true. In our case, the action is to set the `Icon` property.  If the state is `RUN`, we set `Icon` to a green check mark.  And if the state is `STOP`, we set `Icon` to a red cross.

![Peakboard conditional formatting rule Run: if MyMachines row 0 State equals RUN, set the Icon property to a green check mark](/assets/2023-05-08/title.png)
![Peakboard conditional formatting rule Stop: if MyMachines row 0 State equals STOP, set the Icon property to a red cross](/assets/2023-05-08/041.png)

And that's it....no code, no complicated formula.

Here's what the icon looks like in the preview board:

![Peakboard preview of the board My Drilling Machine with a green check mark icon for the RUN state and Start and Stop buttons](/assets/2023-05-08/050.png)

