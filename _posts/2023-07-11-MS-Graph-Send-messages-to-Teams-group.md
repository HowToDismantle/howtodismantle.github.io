---
layout: post
title: "Send Teams messages with the Graph API from Peakboard"
description: "Send a Teams message with the Microsoft Graph API from Peakboard: find group and channel IDs, then post to a channel. With steps, screenshots and a download."
date: 2023-07-11 12:00:00 +0200
tags: msgraph office365
image: /assets/2023-07-11/title.png
read_more_links:
  - name: MS Graph API Documentation - Send chatMessage in channel
    url: https://learn.microsoft.com/en-us/graph/api/channel-post-messages?view=graph-rest-1.0&tabs=http
  - name: MS Graph API - Understand the basis and get started
    url: /microsoft-365/graph-api/basics/
downloads:
  - name: GraphSendMessageToTeamsGroup.pbmx
    url: /assets/2023-07-11/GraphSendMessageToTeamsGroup.pbmx
redirect_from:
  - /MS-Graph-Send-messages-to-Teams-group.html
faq:
  - q: Which permission does the Graph API need to send a Teams message?
    a: "For a signed-in user, the delegated permission `ChannelMessage.Send` is enough to post a message to a Teams channel. `ChannelMessage.Send.Group` is a resource-specific consent permission for a Teams app that is installed in one specific team, and the application permission `Teamwork.Migrate.All` is only supported for migrating messages."
  - q: How is a message sent to a Teams channel with the Graph API?
    a: "With a POST request to `https://graph.microsoft.com/v1.0/teams/{group-id}/channels/{channel-id}/messages` whose JSON body contains the message text. The group ID comes from the endpoint `/groups` and the channel ID from `/teams/{group-id}/allChannels`, and both can be looked up in Graph Explorer."
permalink: /microsoft-365/graph-api/send-teams-message/
---
To send a Teams message with the Microsoft Graph API, we post a JSON body to the endpoint `/teams/{group-id}/channels/{channel-id}/messages`, using a delegated user with the `ChannelMessage.Send` permission. In this article, we look up the group and channel IDs in Graph Explorer and send the message from a Peakboard application with the MS Graph extension.

Teams is one of the best communication tools for companies. This article explains how to send a Teams message from a Peakboard application using the MS Graph API.

Please make sure to read through the basics of using MS Graph API in Peakboard: [MS Graph API - Understand the basis and get started]({% post_url 2023-06-09-MS-Graph-API-Understand-the-basis-and-get-started %})

## Finding the group ID and channel ID

We will later use an API call to send the message to Teams. For this API call, we will need to know the ID of the group and the ID of the channel where the message should be posted in. The easiest way to get these is to use the MS Graph Explorer.

### Group ID

First, call this endpoint to get a list and metadata of all available teams and groups:

{% highlight url %}
https://graph.microsoft.com/v1.0/groups
{% endhighlight %}

Here's the response from the Graph Explorer. The ID is the first element of each list entry.

![Graph Explorer GET call to the groups endpoint with the group id of the Dismantle Team highlighted, used later in Peakboard](/assets/2023-07-11/010.png)

### Channel ID

With the help of the group ID, we can build another call to list the channels of a group. To follow along, we replace the group ID with our own:

{% highlight url %}
https://graph.microsoft.com/v1.0/teams/f2f256ca-7d65-410f-8b57-2fa0499e087a/allChannels
{% endhighlight %}

![Graph Explorer GET call to allChannels of the team with the channel id of MyChannel highlighted for the Peakboard function](/assets/2023-07-11/020.png)

## Which permission does sending a Teams message need?

The permission depends on who sends the message. In this article, a signed-in user sends it, and Microsoft documents `ChannelMessage.Send` as the least privileged delegated permission for posting a message to a channel. `Group.ReadWrite.All` also works, but Microsoft supports it only for backward compatibility, so we don't use it.

`ChannelMessage.Send.Group` is a different kind of permission. It is a resource-specific consent (RSC) permission of the type Application that lets a Teams app send messages to the channels of one team. It is not granted tenant-wide in Microsoft Entra ID: the Teams app declares it in the `authorization.permissions.resourceSpecific` section of its app manifest, and the grant applies only to the team in which the app is installed. A Peakboard application that sends as a signed-in user, like the one in this article, doesn't need it. The application permission that Microsoft lists for this endpoint, `Teamwork.Migrate.All`, is only supported for migrating messages, not for everyday sending.

## Build the call data source

Now let's switch to the Peakboard side and add a _User Function_ data source from the MS Graph extension to the board. We need to provide the Client ID and Tenant ID. We also need to get the authentication for the delegated user ready. Please don't forget to add the `ChannelMessage.Send` permission.

Then, we click on _Add function_ to add a function to this URL. As the screenshot shows, we must provide the group ID and channel ID within the URL.

{% highlight url %}
https://graph.microsoft.com/v1.0/teams/f2f256ca-7d65-410f-8b57-2fa0499e087a/channels/19:3f11d999d7674dc78fbad32e242869bc@thread.tacv2/messages
{% endhighlight %}

The actual message is sent in a JSON formatted body. It must look like this sample (feel free to check Microsoft's [documentation](https://learn.microsoft.com/en-us/graph/api/channel-post-messages?view=graph-rest-1.0&tabs=http)).

{% highlight json %}
{
    "body": {
        "content": "I ain't got a lotta money but I got a lotta style."
    }
}
{% endhighlight %}

However, we want to make a dynamic message that is defined by the end user. That's why we replace the actual message with a variable `$s_message$`. In the next step, we learn how to use this variable.

![Peakboard MS Graph User Function settings with ChannelMessage.Send permission and SendMessage function using $s_message$ body](/assets/2023-07-11/030.png)

## Build the actual call

Finally, we place a text box and a _Send_ button on the canvas. Don't forget to give the text box a proper name (e.g. `MyMessage`). Otherwise, we can't address it in our code.

![Peakboard canvas titled Send Message to Teams channel with a message text box and a Send Message to Teams button](/assets/2023-07-11/040.png)

Here are the Building Blocks behind the button. The Graph function can be found on the right side and dragged onto the BB canvas. Because of the variable we placed in the JSON body of the Graph call earlier, the signature of the function can be easily accessed. Just drag and drop the text box to the `message` parameter of the function call. That's it.

![Peakboard Building Blocks running the SendMessage function with the text of MyMessageText as message parameter](/assets/2023-07-11/050.png)

Here's the final result:

![Peakboard app next to the Teams channel MyChannel, where clicking Send Message to Teams posts the typed text as a new message](/assets/2023-07-11/060.gif)

## More Graph API use cases

The same pattern works for many other parts of Microsoft 365. Our [MS Graph API](/microsoft-365/graph-api/) folder shows how to [show the online status of users](/microsoft-365/graph-api/user-presence/), [report email usage](/microsoft-365/graph-api/email-usage-reports/) and [turn Microsoft Planner into a Kanban board](/microsoft-365/graph-api/microsoft-planner/), and the [calendars](/microsoft-365/calendars/) folder covers [group calendars](/microsoft-365/calendars/group-calendars/) and [room calendars](/microsoft-365/calendars/room-calendars/). To read and answer Teams messages without any Graph calls, the built-in [Teams data source](/microsoft-365/microsoft-teams/) is the easier way.
