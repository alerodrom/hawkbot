from types import SimpleNamespace

from django.test import TestCase

from tracker.models import Channel, DiscordGuild, VoiceActivity
from tracker.services.channel import ChannelService
from tracker.services.discord_guild import DiscordGuildService
from tracker.services.discord_user import DiscordUserService
from tracker.services.voice_activity import VoiceActivityService


def fake_guild(guild_id=1, name="Test Guild", afk_channel=None):
    return SimpleNamespace(id=guild_id, name=name, afk_channel=afk_channel)


class DiscordGuildServiceTests(TestCase):
    async def test_get_or_create_guild_is_idempotent(self):
        guild = fake_guild()

        first = await DiscordGuildService.get_or_create_guild(guild=guild)
        second = await DiscordGuildService.get_or_create_guild(guild=guild)

        self.assertEqual(first.pk, second.pk)
        self.assertEqual(await DiscordGuild.objects.acount(), 1)


class ChannelServiceTests(TestCase):
    async def test_channel_in_guild_without_afk_channel(self):
        guild = fake_guild(afk_channel=None)
        discord_guild = await DiscordGuildService.get_or_create_guild(guild=guild)
        text_channel = SimpleNamespace(id=10, name="general", guild=guild)

        channel = await ChannelService.get_or_create(guild_channel=text_channel, discord_guild=discord_guild)

        self.assertEqual(channel.channel_type, Channel.TEXT)
        self.assertFalse(channel.afk)

    async def test_afk_channel_is_flagged(self):
        afk = SimpleNamespace(id=20)
        guild = fake_guild(afk_channel=afk)
        discord_guild = await DiscordGuildService.get_or_create_guild(guild=guild)
        afk_channel = SimpleNamespace(id=20, name="afk", guild=guild)

        channel = await ChannelService.get_or_create(guild_channel=afk_channel, discord_guild=discord_guild)

        self.assertTrue(channel.afk)


class VoiceActivityServiceTests(TestCase):
    async def test_join_then_leave_closes_the_session(self):
        guild = fake_guild()
        discord_guild = await DiscordGuildService.get_or_create_guild(guild=guild)
        voice = SimpleNamespace(id=30, name="voice", guild=guild)
        channel = await ChannelService.get_or_create(guild_channel=voice, discord_guild=discord_guild)
        user = await DiscordUserService.get_or_create_user(member=SimpleNamespace(id=99, name="alice"))

        await VoiceActivityService.create_voice_activity(user=user, channel=channel)
        await VoiceActivityService.update_voice_activity(user=user, channel=channel)

        activity = await VoiceActivity.objects.aget(user=user, channel=channel)
        self.assertIsNotNone(activity.left_at)
        self.assertGreaterEqual(activity.left_at, activity.joined_at)
