from django.db import models

from hawkbot.models.base import BaseModelMixin


class DiscordGuild(BaseModelMixin):
    guild_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
