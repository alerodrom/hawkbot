from django.contrib import admin


class DiscordUserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "updated_at",
        "discord_id",
        "username",
    )
    search_fields = (
        "discord_id",
        "username",
    )
    readonly_fields = list_display
