from django.contrib.admin import ModelAdmin


class VoiceActivityAdmin(ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "updated_at",
        "joined_at",
        "left_at",
        "time",
        "user",
        "channel",
    )
    search_fields = (
        "joined_at",
        "left_at",
        "user",
        "channel",
    )
    list_filter = (
        "user",
        "channel",
    )
    readonly_fields = list_display + ("time",)
