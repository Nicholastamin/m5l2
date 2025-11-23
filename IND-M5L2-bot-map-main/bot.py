import discord
from discord.ext import commands
from discord import File
from logic import DB_Map
from config import TOKEN  # pastikan config.py berisi: TOKEN = "YourBotToken"

manager = DB_Map("database.db")
manager.create_user_table()

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot started")

@bot.command()
async def start(ctx):
    await ctx.send(f"Halo {ctx.author.name}! Ketik !help_me untuk melihat perintah.")

@bot.command()
async def help_me(ctx):
    await ctx.send(
        "Daftar perintah:\n"
        "!start\n"
        "!help_me\n"
        "!show_city <nama kota>\n"
        "!show_my_cities\n"
        "!remember_city <nama kota>"
    )

@bot.command()
async def remember_city(ctx, *, city_name=""):
    if manager.add_city(ctx.author.id, city_name):
        await ctx.send(f'Kota "{city_name}" berhasil disimpan!')
    else:
        await ctx.send(f'Kota "{city_name}" tidak ditemukan dalam database.')

@bot.command()
async def show_my_cities(ctx):
    cities = manager.select_cities(ctx.author.id)
    if not cities:
        await ctx.send("Belum ada kota yang disimpan.")
        return
    path = f"{ctx.author.id}_cities.png"
    manager.create_graph(path, cities)
    await ctx.send(file=File(path))

@bot.command()
async def show_city(ctx, *, city_name=""):
    if not city_name:
        await ctx.send("Masukkan nama kota setelah perintah !show_city")
        return
    path = f"{ctx.author.id}_{city_name}.png"
    if manager.create_graph(path, [city_name]):
        await ctx.send(file=File(path))
    else:
        await ctx.send(f'Kota "{city_name}" tidak ditemukan dalam database.')

if __name__ == "__main__":
    bot.run(TOKEN)
