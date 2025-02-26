from asgiref.sync import sync_to_async

from tracker.models import Channel, DiscordUser, MessageActivity


class MessageActivityService:

    @classmethod
    @sync_to_async
    def create(cls, user: DiscordUser, channel: Channel, message_content: str):
        MessageActivity.objects.create(
            user=user,
            channel=channel,
            message_content=message_content,
        )
