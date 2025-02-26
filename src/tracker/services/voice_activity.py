from asgiref.sync import sync_to_async
from django.utils.timezone import now

from tracker.models import Channel, DiscordUser, VoiceActivity


class VoiceActivityService:

    @classmethod
    @sync_to_async
    def create_voice_activity(cls, user: DiscordUser, channel: Channel):
        VoiceActivity.objects.create(
            user=user,
            channel=channel,
            joined_at=now(),
        )

    @classmethod
    @sync_to_async
    def update_voice_activity(cls, user: DiscordUser, channel: Channel):
        VoiceActivity.objects.filter(
            user=user,
            channel=channel,
            left_at=None,
        ).update(left_at=now())
