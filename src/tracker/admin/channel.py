from django.contrib import admin


class ChannelAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "updated_at",
        "channel_id",
        "name",
        "channel_type",
        "afk",
        "discord_guild",
    )
    search_fields = ("name",)
    list_filter = (
        "channel_type",
        "discord_guild",
    )
    readonly_fields = list_display
