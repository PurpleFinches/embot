# Embot
Embot is a bot built for Discord, with a lot of inspiration taken by how the old Dystopia bot functioned before it stopped working. It uses **existing** embed servers to fix image and video embeds for Discord posts. Embot supports embedding links for Instagram, Reddit, TikTok, and Twitter/X.

## How it works
On its own, the bot does nothing except modify existing links via a dictionary lookup. It **requires** established embed servers to actually serve the embed, such as g.oginstagram, vxreddit, tnktok, fixvx, etc. When a user posts a link in a monitored Discord channel, the bot will delete the user's post and then repost the embedded link. The link must be the **only** thing in the message for it to work. Links with additional text in the post will be ignored. 

### Deleting a Message
The user who posted the link, and **only** that user, can delete the message by clicking/tapping on the ✖️ emoji in the bot's embedded repost.

A running list of posts is not kept in a separate file, which means that if the bot is ever restarted, it will lose the ability to delete posts made **before** the restart. This could be fixed by giving the posts dictionary its own
file, but it's outside the scope of what I built the bot for.

## Setting it Up
Embot requires Python and the Discord/OS libraries. Place your token in a .env file ``DISCORDTKN={your token}`` and set up the bot in the Discord developer portal. To work, the bot requires the following permissions:

- View Channels
- Send Messages
- Embed Links
- Read Message History
- Add Reactions
- Manage Messages


### Updating Embed Servers
Sometimes, embed servers stop working the way they're supposed to. All embed servers can be updated straight from the "embed_link" dictionary.

``
embed_links = {"instagram.com": ("g.oginstagram.com", "Instagram"),
                   "reddit.com": ("vxreddit.com", "Reddit"),
                   "tiktok.com": ("tnktok.com", "TikTok"),
                   "x.com": ("fixvx.com", "Twitter (Formerly X)"),
                   "twitter.com": ("fixvx.com", "Twitter (Formerly X)")}
``

## AI Disclaimer
AI was **not** used to write this code. I made this as a learning project first and foremost.

## License / Sharing / Replication
MIT License. Do whatever you want with it.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
