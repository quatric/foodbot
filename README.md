# FoodBot

A Discord bot with slash commands for giving people food, plus a couple of
lighthearted "attack" commands (slap, kill, lart) — nothing NSFW. Most of the
templated generators are adapted from
[CloudBot](https://github.com/CloudbotIRC/CloudBot)'s `attacks.py`/`foods.py`
plugins and data files, and from
[Yuuki-Discord/text-responses](https://github.com/Yuuki-Discord/text-responses),
with anything crude, sexual, drug-related, or off-topic (political content,
scraped third-party databases) left out.

## Commands

- **Food**: `/sandwich`, `/taco`, `/burrito`, `/potato`, `/cake`, `/cookie`,
  `/biscuit`, `/icecream`, `/pizza`, `/burger`, `/donut`, `/noodles`,
  `/sushi`, `/coffee`, `/tea`, `/chocolate`, `/muffin`, `/pancake`,
  `/cheese`, `/chicken`, `/cereal`, `/scone`, `/soup`, `/rice`, `/pasta`,
  `/pie`, `/oreo`, `/nugget`, `/milkshake`, `/beer`, `/brekkie`, `/halal`,
  `/kosher`, `/snack`
- **Attacks**: `/slap`, `/kill`, `/lart`
- **Fun**: `/compliment`, `/present`, `/8ball`, `/fortune`, `/joke`
- **User context-menu commands** (right-click a user → Apps): **Slap**,
  **Give Snack**

## User-installable app

Every command is marked with Discord's `allowed_installs`/`allowed_contexts`
options, which makes this a
[user-installable app](https://discord.com/developers/docs/change-log#userinstallable-apps):
users can add it to their own account from the Developer Portal's install
link, and then use its slash commands and context-menu commands in any
server, DM, or group DM — without the bot needing to be added to that server.
This is a supported Discord feature (the app still runs as its own bot user
under the hood), not a self-bot/userbot, which Discord's ToS prohibits.

To enable it: in the Developer Portal, under **Installation**, add "User
Install" as an install type alongside (or instead of) "Guild Install".

## Setup

1. Create an application + bot at https://discord.com/developers/applications
   and copy its token.
2. Under **Bot**, enable no privileged intents (this bot doesn't need any).
3. Invite the bot to your server (or install it to your account — see above)
   with the `applications.commands` and `bot` scopes (Send Messages
   permission is enough).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and fill in your token:

   ```bash
   cp .env.example .env
   ```

   Then edit `.env` so it reads `DISCORD_TOKEN=<your actual token>`.
   `.env` is already in `.gitignore` — never commit it.

6. Run the bot:

   ```bash
   python bot.py
   ```

Slash commands sync automatically on startup. Global command sync can take up
to an hour to propagate the first time; for instant testing during
development, sync to a single guild instead.

## Structure

- `bot.py` — command registration and Discord wiring
- `textgen.py` — small template engine (fills `{placeholders}` in a random
  template from a random, optionally weighted, pool of parts)
- `data/*.json` — CloudBot/Yuuki-style `{"templates": [...], "parts": {...}}`
  data for the templated commands
- `data/*.txt` — plain line-per-entry data (jokes, fortunes, 8-ball answers,
  larts)

Most food and attack commands are just rows in the `FOOD_ITEMS` / `ATTACKS`
lists at the top of `bot.py` — add a new `data/<name>.json` file with a
`templates`/`parts` shape and one line to register it.

## What was left out on purpose

- `flirts.txt` (CloudBot) — explicit pickup lines
- `confucious.txt`, `insult.txt` (Yuuki) — crude/sexual jokes and insults
- `rekts.txt`, `lart` puns overlapping with the above — sexual wordplay
- `doobie.json` (Yuuki) — drug reference
- `nk.txt` (Yuuki) — turned out to be unrelated political propaganda text
- `wine.json` (Yuuki) — a large curated real-world wine list (copyright risk,
  off-theme)
- `nextzeldagame.json`, `randomquestion.json` (Yuuki) — off-topic


---

## Contact

- Email: quatricsoftware@gmail.com
- Discord: https://discord.gg/GDsUqK498S
