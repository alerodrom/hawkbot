from django.db import models

from hawkbot.models.base import BaseModelMixin
from tracker.models.discord_guild import DiscordGuild


class Channel(BaseModelMixin):
    TEXT = "text"
    VOICE = "voice"
    CHANNEL_TYPES = [
        (TEXT, "Text"),
        (VOICE, "Voice"),
    ]

    channel_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    channel_type = models.CharField(max_length=5, choices=CHANNEL_TYPES)
    afk = models.BooleanField(default=False)

    # Relationships
    discord_guild = models.ForeignKey(
        to=DiscordGuild,
        on_delete=models.CASCADE,
        related_name="channels",
    )

    def __str__(self):
        return f"{self.discord_guild.name} {self.name}"
