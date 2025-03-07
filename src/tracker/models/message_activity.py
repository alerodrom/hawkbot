from django.db import models

from hawkbot.models.base import BaseModelMixin
from tracker.models.channel import Channel
from tracker.models.discord_user import DiscordUser


class MessageActivity(BaseModelMixin):
    message_content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    # Relationships
    user = models.ForeignKey(
        to=DiscordUser,
        on_delete=models.CASCADE,
    )
    channel = models.ForeignKey(
        to=Channel,
        on_delete=models.CASCADE,
        limit_choices_to={"channel_type": Channel.TEXT},
    )

    def __str__(self):
        return f"{self.user.username} {self.channel.name}"
