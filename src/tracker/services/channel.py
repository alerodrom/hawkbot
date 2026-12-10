from asgiref.sync import sync_to_async
from discord import VoiceChannel
from discord.abc import GuildChannel

from tracker.models.channel import Channel
from tracker.models.discord_guild import DiscordGuild


class ChannelService:

    @classmethod
    def get_channel_type(cls, guild_channel: GuildChannel) -> str:
        return Channel.VOICE if isinstance(guild_channel, VoiceChannel) else Channel.TEXT

    @classmethod
    def is_afk_channel(cls, guild_channel: GuildChannel) -> bool:
        afk_channel = guild_channel.guild.afk_channel
        return afk_channel is not None and guild_channel.id == afk_channel.id

    @classmethod
    @sync_to_async
    def get_or_create(
        cls,
        guild_channel: GuildChannel,
        discord_guild: DiscordGuild = None,
    ) -> Channel:
        if not discord_guild:
            discord_guild = DiscordGuild.objects.get(guild_id=str(guild_channel.guild.id))

        channel_type = cls.get_channel_type(guild_channel=guild_channel)

        channel, _ = Channel.objects.get_or_create(
            channel_id=str(guild_channel.id),
            discord_guild=discord_guild,
            defaults={
                "name": guild_channel.name,
                "channel_type": channel_type,
                "afk": cls.is_afk_channel(guild_channel=guild_channel),
            },
        )
        return channel
