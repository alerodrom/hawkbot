import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hawkbot.settings")
django.setup()

from discord import Intents

from client import HawkBotClient

token = os.environ.get("DISCORD_TOKEN")

intents = Intents.default()
intents.messages = True
intents.guilds = True
intents.voice_states = True
intents.message_content = True

client = HawkBotClient(intents=intents)
client.run(token=token)
