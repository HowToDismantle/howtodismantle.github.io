---
layout: post
title: "Card Caravan - Bringing Peakboard and Trello together"
description: "Trello boards on a Peakboard screen: we get an API key and token, read Trello lists into styled lists with label colors and create new cards from Peakboard."
date: 2023-10-04 12:00:00 +0200
tags: api
image: /assets/2023-10-04/title.png
read_more_links:
  - name: Learn the basics of Trello
    url: https://trello.com/guide/trello-101
  - name: Trello extension for Peakboard
    url: https://templates.peakboard.com/extensions/Trello/en
downloads:
  - name: trello.pbmx
    url: /assets/2023-10-04/trello.pbmx
redirect_from:
  - /Card-Caravan-Bringing-Peakboard-and-Trello-together.html
permalink: /data-integration/rest-api/trello/
---
Peakboard reads and changes Trello boards through the Trello REST API, authenticated with an API key and a token, so lists and cards can be shown and edited on a shop floor screen. In this article, we load Trello lists into styled lists with card titles and label colors and add buttons to refresh the board and create new cards. More APIs are in our [REST API](/data-integration/rest-api/) folder.

[Trello](https://trello.com) is an online, collaborative list-making tool. In this article, we will learn how to create a Peakboard dashboard that can display and modify Trello lists.

Here is an outline of what we will do in this article:

1. **Get an API key and token from Trello.** Our Peakboard Box needs these to authenticate itself to Trello.
2. **Add data sources for the Trello lists.** These data sources let us read and write to the Trello lists.
3. **Add styled list controls for the Trello lists.** These let us visualize and edit the Trello lists.
   1. **Add the card title.** This lets us see the name of a Trello card.
   2. **Add a label color indicator.** These let us see a Trello card's label color.
   3. **Add a *Move* button.** This button lets us move a Trello card from one list to another.
   4. **Add a *Delete* button.** This button lets us delete a Trello card from a list.
5. **Add a *Refresh All* button.** This button lets us manually refresh all Trello lists.
6. **Add a *Create New* button.** This button lets us add a new Trello card to a list.

This article assumes that you are already familiar with the [basics of Trello](https://trello.com/guide/trello-101).

The [Trello extension](https://templates.peakboard.com/extensions/Trello/en) is required to integrate Trello into Peakboard.


## Get an API key and token from Trello

We need to get an API key and token from Trello. That way, our Peakboard Box can authenticate itself to Trello.

The first step is to create a new Power-Up in Trello. We can do this in the [Power-Ups admin portal](https://trello.com/power-ups/admin).

![Trello Power-Ups and Integrations admin page with the New button highlighted to create a Power-Up for Peakboard access](/assets/2023-10-04/010.png)

Once our Power-Up is created, we can generate an API key for it.

![Trello MyPowerUp settings with the API key menu entry and the Generate a new API key button marked for Peakboard](/assets/2023-10-04/020.png)

We copy down our API key. Then, we generate a token for our Power-Up and copy it down too.

![Trello API key page with the masked API key field and the Token link marked for generating a Peakboard user token](/assets/2023-10-04/030.png)

See [Trello's documentation](https://developer.atlassian.com/cloud/trello/guides/rest-api/api-introduction/#managing-your-api-key) for more information about these steps.


## Add data sources

Here's what our sample Trello board looks like:

![Trello board Go-to-Market Drillingmachine 2000 with To Do, Work in Progress and Done lists used as Peakboard data source](/assets/2023-10-04/040.png)

We will add one data source for each of the lists in our board, giving us three data sources in total.

### Add a data source

Let's add the data source for our *To Do* list. The process is similar for the other two lists.

First, we create a new *Trello Cards* data source.

![Peakboard Designer Add data source menu opened to Extensions, Trello and the Trello Cards TrelloCustomList data source](/assets/2023-10-04/060.png)

Then, we fill out the properties of the data source:

* `AppKey` is our API key from before.
* `UserToken` is our token from before.
* `BoardName` is the name of our Trello board
* `ListName` is the name of our Trello list.

![Peakboard Trello Cards data source MyTrelloToDo with AppKey, UserToken, BoardName and ListName To Do and a card preview](/assets/2023-10-04/050.png)

After this, we repeat the process to add a data source for the other two lists.


## The finished dashboard

The dashboard that we are going to create is a little complicated. So, let's take a look at the finished product now, to see how it all fits together.

![Finished Peakboard Trello dashboard with To Do, WiP and Done lists, move and Delete buttons and the Create New card screen](/assets/2023-10-04/070.png)

{% comment %}
Maybe actually just put the GIF here.
{% endcomment %}

You can also download [the dashboard](/assets/2023-10-04/trello.pbmx) to take a more in-depth look. Note that the preview will not work, because the API key and token have been removed.

We won't go through all the steps of creating this dashboard in great detail. Instead, we will focus on the Trello-specific parts.

## Add styled list controls

First, we add three styled list controls---one for each of our data sources.

There are three parts to our styled list template:
1. **The text that displays the name of the Trello card.**
2. **The ellipse that indicates the Trello card's label color.**
3. **A move botton (for the first two lists) or a delete button (for the third list).**

Let's take a look at each of these in turn.


### Add card name

For our card name, we use a text control. We set the text to the *Name* column of our data source.

![Peakboard Designer Edit template dialog binding the card text control to the Name column of the MyTrelloToDo data source](/assets/2023-10-04/073.png)

### Add label color indicator

For our label color indicator, we use an ellipse control. To make it functional, we add conditional formatting to the ellipse.

![Peakboard Designer Edit template dialog with the green ellipse label indicator selected and its Conditional formatting button](/assets/2023-10-04/075.png)

{% comment %}
Change to checking color directly in future if possible.
{% endcomment %}

We add a rule that checks a card's label, and changes the indicator to the color associated with that label.

For example, we know that in Trello, our "Offline" label is green. So, we add a conditional formatting rule that says, "If the label is 'Offline', then turn the indicator green."

![Peakboard Conditional formatting rule Offline setting the ellipse background color to green when Labels equals Offline](/assets/2023-10-04/080.png)


### Add move and delete buttons

We use a button control for our move and delete buttons. We make our buttons functional by adding a tapped event.

![Peakboard Designer Edit template dialog with the move button selected and its Tapped event script editor icon marked](/assets/2023-10-04/090.png)

Here is the script for the move button:

{% highlight lua %}

local mycard = data.MyTrelloToDo[screens['Screen1'].MyToDoListView.getindex(this)].CardId

data.MyTrelloToDo.movecard(
   mycard, -- String - The ID of the card
   'Work in Progress' -- String - The name of the list that the card should be moved to
)

data.MyTrelloToDo.reload()
data.MyTrelloWiP.reload()

{% endhighlight %}

This script first stores the ID of the card being moved in `mycard`. Then, it calls the `movecard` function to move that card to the next list. Finally, it reloads both affected lists.

Here is the script for the delete button:

{% highlight lua %}

local mycard = data.MyTrelloDone[screens['Screen1'].MyDoneListView.getindex(this)].CardId

data.MyTrelloDone.delete(
   mycard -- String - The ID of the card that should be deleted.
)

data.MyTrelloDone.reload()

{% endhighlight %}

This script first stores the ID of the card to be deleted. Then, it calls the `delete` function to delete the card. Finally, it reloads the affected list.


## Add *Refresh All* button

We use a button control for our *Refresh All* button. We add a simple tapped event that reloads all three data sources.

{% comment %}
![Peakboard Designer with the Refresh All button selected below the Trello lists and its Tapped event script icon marked](/assets/2023-10-04/110.png)
{% endcomment %}

![Peakboard Building Blocks script for the Refresh All button with reload list for MyTrelloDone, MyTrelloToDo and MyTrelloWiP](/assets/2023-10-04/100.png)


## Add *Create New* button

Our *Create New* button will switch the user to a secondary screen, in order to create the new card. So we first create an empty, new screen, named `CreateNew`.

Then, we add a button control with a tapped event that just switches the screen to `CreateNew`.

![Peakboard Designer Screens context menu with Add screen marked and the Create New button with its Tapped event icon](/assets/2023-10-04/120.png)

![Peakboard Building Blocks show screen block with title CreateNew used in the Tapped event of the Create New button](/assets/2023-10-04/130.png)


## Make the *Create new* screen

Now, lets make `CreateNew`. We add two text box controls: one for the new card's subject, and one for the new card's description.

For both text boxes, we select the *Used in scripting* option, and we give it a control name. We will use these control names in our script.

![Peakboard Designer CreateNew screen with Subject and Description text boxes, Used in scripting and control name txtSubject](/assets/2023-10-04/140.png)


Here is the script for the *Create Card* button. It first runs the `addcard` function. It takes the name and description from our text boxes, and uses our first Trello list as the target list. Then, it switches screens and reloads the affected list.

![Peakboard Building Blocks script running addcard with txtSubject, txtBody and target list To Do, then showing Screen1](/assets/2023-10-04/150.png)

Our cancel button has a simple tapped event that just switches the Peakboard Box back to the main screen.

![Peakboard Building Blocks show screen block with title Screen1 used by the Cancel button to return to the main screen](/assets/2023-10-04/160.png)


## Conclusion

And that's it! We now have a dashboard that can view Trello lists, move cards between Trello lists, delete cards from a Trello list, and even add new cards to a Trello list.

Once again, here's the [completed dashboard](/assets/2023-10-04/trello.pbmx) with the API key and token removed. Take a look and try it out yourself!

{% comment %}
## The finished product

Here's a video that demonstrates all the features of this dashboard:

![Peakboard Trello dashboard demo moving cards between To Do, WiP and Done, deleting cards and creating a new Trello card](/assets/2023-10-04/foo.gif)
{% endcomment %}
