---
layout: post
title: "Elevate the Workflow - Building a Next-Gen Continuous Improvement Board with Office 365 To Do"
seo_title: "Continuous improvement board in Peakboard with MS To Do"
description: "A continuous improvement board on Microsoft To Do: with the Office 365 To Do data source, workers create improvement tasks and mark them done in Peakboard."
date: 2025-02-13 03:00:00 +0200
tags: office365
image: /assets/2025-02-13/title.png
image_header: /assets/2025-02-13/title_landscape.png
read_more_links:
  - name: All Office 365 articles
    url: /microsoft-365/
downloads:
  - name: FactoryCITaskTracking.pbmx
    url: /assets/2025-02-13/FactoryCITaskTracking.pbmx
redirect_from:
  - /Elevate-Your-Workflow-Building-a-Next-Gen-Continuous-Improvement-Board-with-Office-365-ToDo.html
permalink: /microsoft-365/microsoft-to-do/
---
Microsoft To Do can serve as the backend of a continuous improvement board, because the Office 365 To Do data source in Peakboard reads and writes the tasks of a To Do list with just a few clicks. In this article, we set up the data source and build a board where factory workers create new improvement tasks and set existing ones to done. Authentication is explained in our [Office 365 data sources guide](/microsoft-365/office-365-data-sources/).

With the new Office 365 data sources, introduced by the Peakboard dev team in early 2025, you can access Microsoft To Do with just a few clicks. In this article, you will learn how to set up the Office 365 To Do data source. We will build a standard board where factory workers can track their daily tasks around improving the production processes --- a "Continuous Improvement (CI) Board."

In our example application, the end user can create new tasks or set existing tasks to "done." The data backend will be a To Do list that is located in our Office 365 space.

To learn how to authenticate with the Office 365 backend, see [Getting started with the new Office 365 Data Sources](/microsoft-365/office-365-data-sources/).

## Set up the backend

To access the Office 365 To Do application, we use [this link](https://to-do.office.com/). For our CI board, we create a dedicated CI list:

![Microsoft To Do with the new list Factory CI containing improvement tasks with due dates, used as Peakboard backend](/assets/2025-02-13/010.png)

## Set up the data source

After having created a new To Do list instance, we [authorize against the Office 365 account](/microsoft-365/office-365-data-sources/). All accessible To Do lists show up in the combo box.

The To Do list itself is a simple table with all the common attributes like title, description, due date, priority, status, etc.

![Peakboard Edit To Do data dialog for MyTodoList, multi-tenant connection authorized, task list Factory CI and task preview](/assets/2025-02-13/020.png)

Later, we want to show all the open tasks in our list to the end user. So, we create a simple dataflow that filters for tasks with the status `notStarted`.

![Peakboard dataflow OpenTasks with a Filter step whose advanced filter keeps tasks where Status equals notStarted](/assets/2025-02-13/030.png)

## Build the main screen

For the main screen, we use a styled list to present the task. We bind this list to the `OpenTasks` dataflow.

![Peakboard styled list bound to OpenTasks on the Los Pollos Hermanos Continuous Improvement Board with Done buttons](/assets/2025-02-13/040.png)

In the list item editor, we choose the attributes to be displayed. In our case, we only add the title and the due date. We also place a button on the item that lets the user set a list item to "Done."

![Peakboard styled list template editor with text controls for the task title, Due by and due date plus a Done button](/assets/2025-02-13/050.png)

Let's look behind the code of the **Done** button. In Building Blocks, there are several blocks that manipulate To Do list items. In our case, we set "task completed" to true. The ID of the task is accessible from the menu. It refers to the current instance of the styled list item. So, we need to connect those two blocks and combine them into a single command, followed by a refresh of the list.

![Peakboard Building Blocks for the Done button setting the To Do task completed by the Id of the styled list item, then reload](/assets/2025-02-13/060.png)

## Create a new task

To let the user create a new task, we build a new screen and let the user jump to that screen.

![Peakboard Tapped script of the Create new Task button using a show screen block to open the NewTask screen](/assets/2025-02-13/070.png)

The screen has text boxes for the title, description, and due date of the new task.

![Peakboard NewTask screen of the Continuous Improvement board with Go Back, Title and Description fields and Create Task](/assets/2025-02-13/080.png)

Let's look at the Building Blocks of the **Create Task** command button. The button calls a function that's provided by the To Do data source. After the creation of the task, we refresh the data source and jump back to the overview screen.

![Peakboard Building Blocks creating a To Do task from txtTitle and txtDescription, reloading MyTodoList and showing Overview](/assets/2025-02-13/090.png)

## Result

This short video shows the final result. We create a new task and then set it to done.

![Peakboard Continuous Improvement Board listing open To Do tasks with due dates, where a new task is created and set to Done](/assets/2025-02-13/result.gif)
