from django.db import models

from hawkbot.models.base import BaseModelMixin


class DiscordUser(BaseModelMixin):
    discord_id = models.CharField(max_length=50, unique=True)
    username = models.CharField(max_length=100)

    def __str__(self):
        return self.username
