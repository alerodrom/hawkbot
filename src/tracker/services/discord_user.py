from asgiref.sync import sync_to_async
from discord import Member

from tracker.models import DiscordUser


class DiscordUserService:

    @classmethod
    @sync_to_async
    def get_or_create_user(cls, member: Member):
        user, created = DiscordUser.objects.get_or_create(
            discord_id=str(member.id),
            defaults={"username": member.name},
        )
        return user
