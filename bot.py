import discord
from discord.ext import commands
from photo import generate_image
from config import TOKEN

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Login sebagai {bot.user}")

@bot.command()
async def gambar(ctx, *, prompt: str):
    await ctx.send("🎨 Membuat gambar...")

    image_bytes, error = generate_image(prompt)

    if error:
        await ctx.send(f"❌ {error}")
        return

    with open("hasil.png", "wb") as f:
        f.write(image_bytes)

    await ctx.send(
        content=f"🖼️ Prompt: **{prompt}**",
        file=discord.File("hasil.png")
    )

bot.run(TOKEN)
