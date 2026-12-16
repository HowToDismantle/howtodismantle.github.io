---
layout: post
title: "From Factory Floor to Chat Window - Peakboard Meets Microsoft Teams"
seo_title: "Microsoft Teams chat integrated into a Peakboard app"
description: "Microsoft Teams on the shop floor: with the Office 365 Teams data source, we build a chat client where factory workers read, send and answer channel messages."
date: 2025-07-15 00:00:00 +0000
tags: office365
image: /assets/2025-07-15/title.png
image_header: /assets/2025-07-15/title_landscape.png
bg_alternative: true
read_more_links:
  - name: All Office 365 articles
    url: /microsoft-365/
  - name: Elevate Your Workflow - Building a Next-Gen Continuous Improvement Board with Office 365 ToDo
    url: /microsoft-365/microsoft-to-do/
downloads:
  - name: TeamsDemo.pbmx
    url: /assets/2025-07-15/TeamsDemo.pbmx
redirect_from:
  - /From-Factory-Floor-to-Chat-Window-Peakboard-Meets-Microsoft-Teams.html
permalink: /microsoft-365/microsoft-teams/
---
The Office 365 Teams data source in Peakboard reads the messages of a Teams channel and sends new messages and replies, so factory workers and office staff can talk in the same channel without a PC. In this article, we set up the data source and build a simple chat client in Peakboard. To send messages through the Graph API directly, see [Send Teams messages with the Graph API](/microsoft-365/graph-api/send-teams-message/).

We've published many articles on how to integrate [Office 365 with Peakboard](/microsoft-365/). In this article, we'll take a look at Office 365 again---but this time, we'll explain how to integrate Microsoft Teams into Peakboard.

## Example use cases

Companies often use Microsoft Teams to create a link between factory workers and office workers. So it makes sense to integrate Teams into a Peakboard application, in order to further improve communication between the office and factory. 

You can also use Peakboard + Teams to let factory machines communicate with office workers. For example, suppose a machine---connected via OPC UA or another protocol---runs into an error. Then, it can use a Teams channel to notify the office workers automatically. The workers can analyze and discuss the problem, all within the same Teams channel.

And these are just two examples. The combination of Peakboard and Teams makes for an effective communications solution, useful in a wide range of scenarios.

In this article, we'll explain how to build a simple chat client that integrates into Teams. This chat client lets factory workers communicate with office workers. The factory workers can send messages, view responses, and respond to messages.


## Set up the data source

First, we create a new Teams data source. Then, we set up authentication for the data source. If you're not sure how to do this, check out our [Office 365 getting started guide](/microsoft-365/office-365-data-sources/). The authentication process is the same for every Office 365 data source.

Next we select the team and the channel that we want the factory workers to use. We select the *Dismantle Team* team and the *Frontline Operations* channel.

Then, we set the *Retrieve messages from* setting. There are three modes that we can choose from:
1. Get all messages: top-level messages and replies.
2. Get top-level messages.
3. Get the replies for a specific top-level message.

For our example, we choose the first option. That way, the factory workers can see all the messages in the channel, including the replies.

![Peakboard Edit Teams data dialog with team Dismantle Team, channel Frontline Operations and Retrieve messages from set to All](/assets/2025-07-15/010.png)

## Build the data flows

Next, we build some data flows to process the data source's output.

### Clean up data source output

First, we build a data flow that cleans up the raw output from the data source:
1. Format the date.
1. Filter out all message rows with empty messages.
1. Create a new column that we can use later to display the messages in a styled list.

![Peakboard dataflow DF_AllMessages with date format, Filter and Add column step creating UserDate from User and Date](/assets/2025-07-15/020.png)

### Get top-level messages

We want to be able to view only the top-level messages. To do this, we create another data flow. This data flow filters out all the replies, by removing any message that contains a parent.

![Peakboard dataflow DF_ChannelMessages with a Filter step keeping only Teams messages whose Parent column is empty](/assets/2025-07-15/030.png)

### Get replies to a message

We also want to be able to view the replies to a message. To do this, we create a variable called `ActiveChannelMessageID`. Whenever the user clicks the button to view the replies of a top-level message, this variable is filled with the message's ID. Our data flow uses a filter to find the messages that have this message ID as their `Parent` value.

![Peakboard dataflow DF_ActiveReplies filtering messages whose Parent equals the ActiveChannelMessageID variable](/assets/2025-07-15/040.png)

## Build the UI

Now, let's build the UI.

### View top-level messages
To show the top-level messages, we use a styled list. We bind it to the data flow for the top-level messages.

![Peakboard styled list bound to DF_ChannelMessages with Edit template showing a Teams message card, subject and reply count](/assets/2025-07-15/050.png)

### View replies button
Next, we create a Building Blocks script for the *view replies* button. Here's how it works:
1. Set the `ActiveChannelMessageID` variable to the ID of the message that the user wants to see the replies to.
1. Reload the data flow for the replies. That way, the data flow updates its output for the new `ActiveChannelMessageID`.

### Display replies
To display the replies, we use a second styled list. It automatically makes itself visible when the `ActiveChannelMessageID` variable is set. It does this by using conditional formatting. For more details, check out the [PBMX](/assets/2025-07-15/TeamsDemo.pbmx) for this example.

![Peakboard Building Blocks setting ActiveChannelMessageID to the message Id and running reload and await on DF_ActiveReplies](/assets/2025-07-15/055.png)

### Send message
As soon as the user clicks the *New post* button, a group of controls make themselves visible. They function like a pop-up window. The user uses these controls to send their message.

![Peakboard Teams screen with the PostPopUp group of subject and body text boxes plus Post and Cancel buttons for a new post](/assets/2025-07-15/060.png)

To forward the new message to Teams, we use a Building Block that's provided by the data source (listed under *Controls > Teams*). The user can send a top-level message (as in the following screenshot), or they can send a reply. If they want to send a reply, they need to provide the channel message ID.

![Peakboard Post button script sending a Teams message with subject from Teams_DemoChannel, reloading and hiding PostPopUp](/assets/2025-07-15/065.png)

## Result

The following video shows the final product in action. The user clicks on the replies button and the thread opens up on the right side of the screen. Afterwards, the user sends a reply, which the app forwards to Teams.

![Peakboard Microsoft Teams chat client listing channel posts with reply counts, opening a thread and sending a reply](/assets/2025-07-15/result.gif)

