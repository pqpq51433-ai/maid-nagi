import os
import discord
from discord.ext import commands

# ==========================================
# USER IDS
# ==========================================
CREATOR_ID = 1371523642957234328
AIDEN_ID = 889579889290772541
QUEOXY_ID = 1361587701542813827
MANGA_PERSON_ID = 1363887918778683713

# ==========================================
# BOT SETUP
# ==========================================
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
)

# ==========================================
# NAGI PERSONALITY
# ==========================================
NAGI_NAME = "Nagi"

MANGA_PERSON_RESPONSE = (
    "Oh, Nagi! Your manga isn't good at all!"
)

CREATOR_DEFAULT = (
    "My creator! Welcome back! Do you need anything?"
)

CREATOR_RESPONSES = {
    "hi": "M-My creator?! Welcome back! Hmph! It's not like I missed you!",
    "hello": "Oh! My creator is here! Welcome back!",
    "tea pls": "Certainly, My creator! Your tea is ready~ ☕",
    "good morning": "Good morning, My creator! Have a wonderful day!",
    "ohayō": "おはようございます、My creator！",
    "how is your creater": "My creator is the best! Obviously! Hmph!",
    "i'm onwer": "My creator! You don't need to prove yourself to me!",
}

FRIEND_RESPONSES = {
    AIDEN_ID: "Oh, Aiden! Don't cause trouble today, okay?",
    QUEOXY_ID: "Queoxy! You're here! Hmph, not that I was waiting!",
}

RESPONSES = {
    "hi": "H-Hey! Welcome! It's not like I was waiting for you!",
    "hello": "Oh! Hello there! Welcome~",
    "good morning": "Good morning~! Have a lovely day!",
    "ohayō": "おはようございます！来てくれてありがとう！",
    "nagi": "Yes, yes! I heard you! Hmph!",
    "nagi ?": "Huh?! What is it?! I'm right here!",
    "what happened to you": "Nothing happened! Stop worrying about me!",
    "what about kami": "Ugh, why are we talking about her again?!",
    "how is your creater": "My creator is npcllife! They're the one who made me!",
    "are u gay": "W-WHAT?! Why are you asking me that?!",
    "fortnite token": "FORTNITE TOKEN?! What are you even talking about?!",
    "i'm onwer": "Owner? Hmph! Prove it first!",
    "im rendez._vous": "Oh, rendez._vous! You're here again! Hmph!",
    "tea pls": "Certainly, sir! Your tea is ready~ ☕",
    "i'm": "Hm? You were saying something?",
    "uwu": "W-What is that supposed to mean?!",
    "meow": "M-Meow?! I'm not a cat! Don't get any ideas!",
    "i will kiss you": "W-WHAT?! Warn me before saying things like that!",
    "good morning mommy": "G-Good morning?! And don't call me mommy!",
    "mommy": "M-MOMMY?! I'm a guy! Get your words straight!",
    ".": "...That's all? Seriously?",
    "..": "Did you forget what you wanted to say?",
    "...": "Are you trying to tell me something?",
    "1": "2",
    "2": "3",
    "3": "4",
    "4": "5",
    "5": "6",
    "6": "7",
    "7": "8",
    "8": "9",
    "9": "10",
    "67": "WHO EVEN SAYS 67 IN 2027?!",
}

REACTIONS = {
    "uwu": "😳",
    "meow": "🙀",
    "i will kiss you": "😳",
    "good morning mommy": "😳",
    "mommy": "😵",
}

MANGA_TRIGGERS = {"manga", "nagi", "hi", "hello"}
CREATOR_TRIGGERS = {"creator", "my creator", "npcllife"}
FRIEND_TRIGGERS = {"aiden", "aiden brian", "queoxy"}


@bot.event
async def on_ready():
    print(f"{NAGI_NAME} is online as {bot.user} (ID: {bot.user.id})")


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    content = message.content.strip().lower()
    author_id = message.author.id

    # 1. Highest priority: Manga person
    if author_id == MANGA_PERSON_ID and content in MANGA_TRIGGERS:
        await message.channel.send(MANGA_PERSON_RESPONSE)
        return

    # 2. Creator responses
    if author_id == CREATOR_ID:
        if content in CREATOR_RESPONSES:
            await message.channel.send(CREATOR_RESPONSES[content])
            return
        if content in CREATOR_TRIGGERS:
            await message.channel.send(CREATOR_DEFAULT)
            return

    # 3. General responses + optional reaction
    if content in RESPONSES:
        await message.channel.send(RESPONSES[content])
        if content in REACTIONS:
            try:
                await message.add_reaction(REACTIONS[content])
            except discord.HTTPException:
                pass
        return

    # 4. Friend responses
    if author_id in FRIEND_RESPONSES and content in FRIEND_TRIGGERS:
        await message.channel.send(FRIEND_RESPONSES[author_id])
        return

    # 5. Commands
    await bot.process_commands(message)


def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError(
            "DISCORD_TOKEN is not set. Add it in GitHub Codespaces Secrets and restart the codespace."
        )
    bot.run(token)


if __name__ == "__main__":
    main()
