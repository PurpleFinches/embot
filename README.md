# Embot

Embot is a straightforward Discord bot built with a lot of inspiration from Dystopia. Its goal is to embed social media links for users, and supports embedding
links for Instagram, Reddit, TikTok, and X/Twitter.

## How it works
The bot will only embed a link provided it is the only thing sent in the message. Provided the user only posts the link in the discord message, the bot will
find an key:value pair to replace the link with, using already available embed services to replace the links.

## Deleting a Message
A user can delete the message by clicking on the ✖️ emoji in the bot's embed. A running list of posts is not kept in a separate file, which means that if the 
bot is ever restarted, it will lose the ability to delete any posts made before it was restarted. This could be fixed by giving the posts dictionary its own
file, but it's outside the scope of what I built the bot for.

## AI Disclaimer
No AI was used to make this. I made this as a learning project that also had a purpose.

## License
MIT License. Do whatever you want with it.
