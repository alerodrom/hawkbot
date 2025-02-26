from django.db import models

from hawkbot.models.base import BaseModelMixin
from tracker.models.channel import Channel
from tracker.models.discord_user import DiscordUser


class VoiceActivity(BaseModelMixin):
    joined_at = models.DateTimeField(null=True, blank=True)
    left_at = models.DateTimeField(null=True, blank=True)

    # Relationships
    user = models.ForeignKey(
        to=DiscordUser,
        on_delete=models.CASCADE,
    )
    channel = models.ForeignKey(
        to=Channel,
        on_delete=models.CASCADE,
        limit_choices_to={"channel_type": Channel.VOICE},
    )
