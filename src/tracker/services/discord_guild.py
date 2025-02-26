from asgiref.sync import sync_to_async
from discord import Guild

from tracker.models.discord_guild import DiscordGuild


class DiscordGuildService:

    @classmethod
    @sync_to_async
    def get_or_create_guild(cls, guild: Guild) -> DiscordGuild:
        instance, _ = DiscordGuild.objects.get_or_create(
            guild_id=str(guild.id),
            defaults={"name": guild.name},
        )
        return instance
