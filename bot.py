import json
import os
import random
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

from textgen import TextGenerator

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
DATA_DIR = Path(__file__).parent / "data"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Lets every command here be installed to a user's own account (a "user app")
# and used in servers, DMs, and group DMs -- not just from a server the bot
# has been added to. This is Discord's supported user-install feature, not
# self-botting: the app still runs as its own bot user, it's just also
# reachable from a person's personal command list. See:
# https://discord.com/developers/docs/change-log#userinstallable-apps
USER_INSTALLABLE = app_commands.allowed_installs(guilds=True, users=True)
ALL_CONTEXTS = app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)


def installable(command):
    """Applies the user-install + all-contexts decorators to a command."""
    return ALL_CONTEXTS(USER_INSTALLABLE(command))


def load_json(name: str) -> dict:
    with open(DATA_DIR / f"{name}.json", encoding="utf-8") as f:
        return json.load(f)


def load_lines(name: str) -> list[str]:
    with open(DATA_DIR / f"{name}.txt", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f if line.strip()]


# Each entry: (command name, emoji, description, data file). The generator
# templates all come from the JSON's own {user}-style placeholders (see
# textgen.py), so registering a new one is just adding a row here.
FOOD_ITEMS = [
    ("beer", "🍺", "Hand someone a beer!", "beer"),
    ("brekkie", "🍳", "Give someone breakfast!", "brekkie"),
    ("burger", "🍔", "Give someone a burger!", "burger"),
    ("burrito", "🌯", "Give someone a burrito!", "burrito"),
    ("cake", "🍰", "Give someone an awesome cake!", "cake"),
    ("cereal", "🥣", "Give someone a bowl of cereal!", "cereal"),
    ("cheese", "🧀", "Give someone some cheese!", "cheese"),
    ("chicken", "🍗", "Give someone a chicken dish!", "chicken"),
    ("chocolate", "🍫", "Give someone some chocolate!", "chocolate"),
    ("coffee", "☕", "Hand someone a coffee!", "coffee"),
    ("cookie", "🍪", "Give someone a cookie!", "cookie"),
    ("donut", "🍩", "Give someone a donut!", "donut"),
    ("halal", "🍛", "Give someone a halal dish!", "halal"),
    ("icecream", "🍦", "Give someone some ice cream!", "icecream"),
    ("kosher", "🍛", "Give someone a kosher dish!", "kosher"),
    ("milkshake", "🥤", "Give someone a milkshake!", "milkshake"),
    ("muffin", "🧁", "Give someone a muffin!", "muffin"),
    ("noodles", "🍜", "Give someone a bowl of noodles!", "noodles"),
    ("nugget", "🍗", "Give someone some nuggets!", "nugget"),
    ("oreo", "🍪", "Give someone some Oreos!", "oreo"),
    ("pancake", "🥞", "Give someone some pancakes!", "pancake"),
    ("pasta", "🍝", "Give someone a plate of pasta!", "pasta"),
    ("pie", "🥧", "Give someone a slice of pie!", "pie"),
    ("pizza", "🍕", "Send someone a pizza!", "pizza"),
    ("potato", "🥔", "Give someone a tasty little potato!", "potato"),
    ("rice", "🍚", "Give someone a bowl of rice!", "rice"),
    ("sandwich", "🥪", "Give someone a tasty sandwich!", "sandwich"),
    ("scone", "🥐", "Give someone a scone!", "scone"),
    ("soup", "🍲", "Give someone a bowl of soup!", "soup"),
    ("sushi", "🍣", "Give someone some sushi!", "sushi"),
    ("taco", "🌮", "Give someone a taco!", "taco"),
    ("tea", "🍵", "Hand someone a cup of tea!", "tea"),
]

ATTACKS = [
    ("kill", "🔪", '"Kill" someone (all in good fun).', "kills"),
    ("slap", "👋", "Slap someone!", "slaps"),
]


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user} ({bot.user.id})")


def register_generated_command(name: str, emoji: str, description: str, data_file: str, *, requires_target: bool):
    """Registers a slash command whose reply is produced by a CloudBot-style
    TextGenerator template (see data/<data_file>.json)."""
    data = load_json(data_file)

    if requires_target:

        @app_commands.describe(user="Who to target")
        async def handler(interaction: discord.Interaction, user: discord.Member):
            generator = TextGenerator(data["templates"], data["parts"], variables={"user": user.mention})
            await interaction.response.send_message(f"{emoji} {interaction.user.mention} {generator.generate_string()}")
    else:

        @app_commands.describe(user="Who to give it to (defaults to you)")
        async def handler(interaction: discord.Interaction, user: discord.Member | None = None):
            target = user or interaction.user
            generator = TextGenerator(data["templates"], data["parts"], variables={"user": target.mention})
            await interaction.response.send_message(f"{emoji} {interaction.user.mention} {generator.generate_string()}")

    handler.__name__ = name
    command = installable(app_commands.command(name=name, description=description)(handler))
    bot.tree.add_command(command)


for name, emoji, description, data_file in FOOD_ITEMS:
    register_generated_command(name, emoji, description, data_file, requires_target=False)

for name, emoji, description, data_file in ATTACKS:
    register_generated_command(name, emoji, description, data_file, requires_target=True)


# ---------- misc fun commands (alphabetical by command name) ----------

BISCUITS = [
    "Bourbon Cream",
    "Caramel Digestive",
    "Caramel Wafer",
    "Chocolate Digestive",
    "Chocolate Finger",
    "Chocolate Hobnob",
    "Custard Cream",
    "Digestive",
    "Fig Roll",
    "Fruit Shortcake",
    "Ginger Nut",
    "Hobnob",
    "Jammie Dodger",
    "Lemon Puff",
    "Malted Milk",
    "Nice",
    "Oatie",
    "Rich Tea",
    "Rich Tea Finger",
    "Shortbread Round",
]
BISCUIT_FLAVORS = [
    "delectable",
    "delicious",
    "gorgeous",
    "irresistible",
    "luscious",
    "mouth watering",
    "scrumptious",
    "tasty",
    "yummy",
]
BISCUIT_METHODS = ["buys", "force feeds", "gets", "gives", "grants", "makes"]

COMPLIMENTS = load_json("compliments")
EIGHT_BALL = load_lines("8ball")
FORTUNES = load_lines("fortunes")
JOKES = load_lines("jokes")
LARTS = load_lines("larts")
NEXT_ZELDA_GAME = load_json("nextzeldagame")
PRESENTS = load_json("presents")
RANDOM_QUESTION = load_json("randomquestion")

SNACKS = [
    "almonds",
    "animal crackers",
    "an apple",
    "a bagel",
    "a banana",
    "beef jerky",
    "bread",
    "a brownie",
    "a carrot",
    "cashews",
    "celery",
    "cheese balls",
    "Cheetos",
    "Cheez-Its",
    "cherries",
    "Chex Mix",
    "Chips Ahoy! cookies",
    "chocolate",
    "a coconut",
    "a corn dog",
    "crackers",
    "a cupcake",
    "a donut",
    "Doritos",
    "french fries",
    "Fritos",
    "a Fruit Roll-Up",
    "fruit snacks",
    "Funyuns",
    "Goldfish",
    "graham crackers",
    "a granola bar",
    "grapes",
    "gummy bears",
    "a hot dog",
    "Jell-O",
    "a kiwi",
    "marshmallows",
    "a muffin",
    "nachos",
    "Nilla wafers",
    "a Nutty Bar",
    "an Oatmeal Creme Pie",
    "an orange",
    "Oreos",
    "a peach",
    "peanuts",
    "pecans",
    "a plum",
    "a Pop Tart",
    "popcorn",
    "potato chips",
    "pretzels",
    "Pringles",
    "pudding",
    "rice cakes",
    "Ritz crackers",
    "Ruffles",
    "a snack cake",
    "strawberries",
    "sunflower seeds",
    "swiss rolls",
    "Takis",
    "Teddy Grahams",
    "Tostitos",
    "Trail Mix",
    "Triscuits",
    "Twinkies",
    "watermelon",
    "Wheat Thins",
    "yogurt",
    "a Zebra Cake",
]


@installable
@bot.tree.command(name="8ball", description="Ask the magic 8-ball a question.")
@app_commands.describe(question="Your yes/no question")
async def eight_ball(interaction: discord.Interaction, question: str):
    answer = random.choice(EIGHT_BALL)
    await interaction.response.send_message(f"🎱 **{question}**\n{answer}")


@installable
@bot.tree.command(name="biscuit", description="Give someone a biscuit!")
@app_commands.describe(user="Who to give it to (defaults to you)")
async def biscuit(interaction: discord.Interaction, user: discord.Member | None = None):
    target = user or interaction.user
    name = random.choice(["bickie", "biscuit"])
    flavor = random.choice(BISCUIT_FLAVORS)
    kind = random.choice(BISCUITS)
    method = random.choice(BISCUIT_METHODS)
    await interaction.response.send_message(
        f"🍪 {interaction.user.mention} {method} {target.mention} a {flavor} {kind} {name}!"
    )


@installable
@bot.tree.command(name="compliment", description="Give someone a nice compliment!")
@app_commands.describe(user="Who to compliment (defaults to you)")
async def compliment(interaction: discord.Interaction, user: discord.Member | None = None):
    target = user or interaction.user
    generator = TextGenerator(COMPLIMENTS["templates"], COMPLIMENTS["parts"], variables={"user": target.mention})
    await interaction.response.send_message(f"💬 {generator.generate_string()}")


@installable
@bot.tree.command(name="fortune", description="Get a random fortune cookie message.")
async def fortune(interaction: discord.Interaction):
    await interaction.response.send_message(f"🥠 {random.choice(FORTUNES)}")


@installable
@bot.tree.command(name="joke", description="Hear a random joke.")
async def joke(interaction: discord.Interaction):
    await interaction.response.send_message(f"😄 {random.choice(JOKES)}")


@installable
@bot.tree.command(name="lart", description="LART someone (Luser Attitude Readjustment Tool).")
@app_commands.describe(user="Who to target")
async def lart(interaction: discord.Interaction, user: discord.Member):
    line = random.choice(LARTS).format(user=user.mention)
    await interaction.response.send_message(f"⚡ {interaction.user.mention} {line}")


@installable
@bot.tree.command(name="nextzelda", description="Generate a fake next Zelda game announcement.")
async def next_zelda(interaction: discord.Interaction):
    generator = TextGenerator(NEXT_ZELDA_GAME["templates"], NEXT_ZELDA_GAME["parts"])
    await interaction.response.send_message(f"🗡️ {generator.generate_string()}")


@installable
@bot.tree.command(name="present", description="Give someone a surprise present!")
@app_commands.describe(user="Who to give a present to (defaults to you)")
async def present(interaction: discord.Interaction, user: discord.Member | None = None):
    target = user or interaction.user
    generator = TextGenerator(PRESENTS["templates"], PRESENTS["parts"], variables={"user": target.mention})
    await interaction.response.send_message(f"🎁 {interaction.user.mention} {generator.generate_string()}!")


@installable
@bot.tree.command(name="randomquestion", description="Get a bizarre random question.")
async def random_question(interaction: discord.Interaction):
    generator = TextGenerator(RANDOM_QUESTION["templates"], RANDOM_QUESTION["parts"])
    await interaction.response.send_message(f"❓ {generator.generate_string()}")


@installable
@bot.tree.command(name="snack", description="Hand someone a random snack!")
@app_commands.describe(user="Who to hand the snack to (defaults to you)")
async def snack(interaction: discord.Interaction, user: discord.Member | None = None):
    target = user or interaction.user
    await interaction.response.send_message(
        f"🍿 {interaction.user.mention} hands {target.mention} {random.choice(SNACKS)}!"
    )


# ---------- user context-menu commands (right-click a user -> Apps -> ...) ----------


@installable
@bot.tree.context_menu(name="Slap")
async def slap_context_menu(interaction: discord.Interaction, member: discord.Member):
    data = load_json("slaps")
    generator = TextGenerator(data["templates"], data["parts"], variables={"user": member.mention})
    await interaction.response.send_message(f"👋 {interaction.user.mention} {generator.generate_string()}")


@installable
@bot.tree.context_menu(name="Give Snack")
async def snack_context_menu(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message(
        f"🍿 {interaction.user.mention} hands {member.mention} {random.choice(SNACKS)}!"
    )


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Set the DISCORD_TOKEN environment variable before running the bot.")
    bot.run(TOKEN)
