from django.contrib import admin


class MessageActivityAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "updated_at",
        "user",
        "channel",
    )
    search_fields = (
        "user__username",
        "channel__name",
    )
    list_filter = (
        "channel",
        "user",
    )
    readonly_fields = list_display
