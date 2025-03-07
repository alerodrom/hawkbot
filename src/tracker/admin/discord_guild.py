from django.contrib import admin


class DiscordGuildAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "updated_at",
        "guild_id",
        "name",
    )
    search_fields = (
        "name",
        "guild_id",
    )
    readonly_fields = list_display
