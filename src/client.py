import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hawkbot.settings")
django.setup()


import logging

from discord import Client, Member, Message, VoiceChannel, VoiceState

from tracker.services.channel import ChannelService
from tracker.services.discord_guild import DiscordGuildService
from tracker.services.discord_user import DiscordUserService
from tracker.services.message_activity import MessageActivityService
from tracker.services.voice_activity import VoiceActivityService

logger = logging.getLogger(__name__)


class HawkBotClient(Client):
    async def on_ready(self) -> None:
        logger.info(f"Logged on as {self.user}!")
        await self.register_guilds_and_channels()

    async def register_guilds_and_channels(self) -> None:
        for guild in self.guilds:
            discord_guild = await DiscordGuildService.get_or_create_guild(guild=guild)

            for guild_channel in guild.text_channels + guild.voice_channels:
                await ChannelService.get_or_create(
                    guild_channel=guild_channel,
                    discord_guild=discord_guild,
                )

    async def on_voice_state_update(self, member: Member, before: VoiceState, after: VoiceState) -> None:
        if member.bot:
            return
        user = await DiscordUserService.get_or_create_user(member=member)

        after_channel = await self.get_channel(voice_channel=after.channel)
        before_channel = await self.get_channel(voice_channel=before.channel)

        # User join to a voice channel
        if before.channel is None and after.channel is not None:
            logger.info(f"{member} connected to {after.channel.name}")
            await VoiceActivityService.create_voice_activity(
                user=user,
                channel=after_channel,
            )

        # User leave a voice channel
        elif before.channel is not None and after.channel is None:
            logger.info(f"{member} disconnected from {before.channel.name}")
            await VoiceActivityService.update_voice_activity(
                user=user,
                channel=before_channel,
            )

        # User change voice channel
        elif before.channel is not None and after.channel is not None and before.channel != after.channel:
            logger.info(f"{member} disconnected from {before.channel.name} and connected to {after.channel.name}")
            await VoiceActivityService.update_voice_activity(
                user=user,
                channel=before_channel,
            )
            await VoiceActivityService.create_voice_activity(
                user=user,
                channel=after_channel,
            )

    async def on_message(self, message: Message) -> None:
        if message.author.bot or message.guild is None:
            return
        logger.debug("Message from %s in #%s", message.author, message.channel)

        user = await DiscordUserService.get_or_create_user(
            member=message.author,
        )
        channel = await ChannelService.get_or_create(
            guild_channel=message.channel,
        )
        await MessageActivityService.create(
            user=user,
            channel=channel,
            message_content=message.content,
        )

    async def get_channel(self, voice_channel: VoiceChannel):
        return await ChannelService.get_or_create(guild_channel=voice_channel) if voice_channel else None
