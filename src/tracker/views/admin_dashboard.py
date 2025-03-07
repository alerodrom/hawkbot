from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import ExpressionWrapper, F, OuterRef, Q, Subquery, Sum, fields
from django.shortcuts import render

from tracker.models import DiscordUser, VoiceActivity


@staff_member_required
def admin_dashboard(request):
    discord_users = (
        DiscordUser.objects.annotate(
            total_voice_activity_time=Sum(
                ExpressionWrapper(
                    F("voiceactivity__left_at") - F("voiceactivity__joined_at"),
                    output_field=fields.DurationField(),
                ),
                filter=Q(voiceactivity__channel__afk=False),
            ),
            last_time_online=Subquery(
                VoiceActivity.objects.filter(
                    user_id=OuterRef("pk"),
                    left_at__isnull=False,
                )
                .order_by("-left_at")
                .values("left_at")[:1],
            ),
        )
        .filter(
            total_voice_activity_time__isnull=False,
        )
        .order_by(
            "-total_voice_activity_time",
        )
    )
    ctx = {
        "title": "Dashboard",
        "discord_users": discord_users,
    }

    return render(
        request=request,
        template_name="admin/dashboard.html",
        context=ctx,
    )
