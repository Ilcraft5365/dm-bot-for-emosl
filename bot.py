import discord, httpx, datetime, os

token = os.environ['DISCORD_TOKEN']
friend = int(os.environ['FRIEND_ID'])
gkey = os.environ['GEMINI_KEY']

bot = discord.Client(intents=discord.Intents.default())

@bot.event
async def on_ready():
    d = datetime.date.today().strftime("%A, %B %d")
    p = (
        "Write a short warm good-morning message "
        "for a friend. He needs to write a plan for a script for a videogame we are making. Today is " + d + ". "
        "Under 4 sentences, make it sound agressive and motivating."
    )
    async with httpx.AsyncClient() as c:
        r = await c.post(
            "https://generativelanguage.googleapis.com/"
            "v1beta/models/gemini-3.5-flash-lite:generateContent",
            headers={"x-goog-api-key": gkey},
            json={"contents":[{"parts":[{"text":p}]}]}
        )
    text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    user = await bot.fetch_user(friend)
    await user.send(text)
    print("Sent:", text)
    await bot.close()

bot.run(token)
