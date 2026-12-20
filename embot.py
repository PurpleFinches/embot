import discord
import os

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

posts = {}


@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if len(message.content.split()) != 1:
        return

    link = message.content
    embed_links = {"instagram.com": ("g.oginstagram.com", "Instagram"),
                   "reddit.com": ("vxreddit.com", "Reddit"),
                   "tiktok.com": ("tnktok.com", "TikTok"),
                   "x.com": ("fixvx.com", "Twitter (Formerly X)"),
                   "twitter.com": ("fixvx.com", "Twitter (Formerly X)")}

    for weblink, (embedlink, name) in embed_links.items():
        if f"/{weblink}" in link or f".{weblink}" in link:
            formatted_link = link.replace(weblink, embedlink)
            sent = await message.channel.send(f"{message.author.mention}: [{name}]({formatted_link})")
            posts[sent.id] = message.author.id
            await sent.add_reaction("✖️")
            await message.delete()


@client.event
async def on_raw_reaction_add(payload):
    if payload.message_id in posts:
        if str(payload.emoji) == "✖️":
            if payload.user_id == posts[payload.message_id]:
                channel = client.get_channel(payload.channel_id)
                reactmsg = await channel.fetch_message(payload.message_id)
                await reactmsg.delete()

client.run(os.environ["DISCORDTKN"])
