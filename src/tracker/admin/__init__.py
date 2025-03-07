from django.contrib import admin
from django.urls import path, reverse
from django.utils.html import format_html

from ..models import Channel, DiscordGuild, DiscordUser, MessageActivity, VoiceActivity
from ..views.admin_dashboard import admin_dashboard
from .channel import ChannelAdmin  # noqa
from .discord_guild import DiscordGuildAdmin  # noqa
from .discord_user import DiscordUserAdmin  # noqa
from .message_activity import MessageActivityAdmin  # noqa
from .voice_activity import VoiceActivityAdmin  # noqa


class CustomAdminSite(admin.AdminSite):

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(route="dashboard/", view=self.admin_view(admin_dashboard), name="admin_dashboard"),
        ]
        return custom_urls + urls

    def dashboard_link(self):
        url = reverse("admin_dashboard")
        return format_html('<a href="{}">📊 Go to dashboard</a>', url)


site = CustomAdminSite()
admin.site = site
admin.site.index_template = "admin/custom_index.html"

admin.site.register(Channel, ChannelAdmin)
admin.site.register(DiscordGuild, DiscordGuildAdmin)
admin.site.register(DiscordUser, DiscordUserAdmin)
admin.site.register(MessageActivity, MessageActivityAdmin)
admin.site.register(VoiceActivity, VoiceActivityAdmin)
