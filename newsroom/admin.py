from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from newsroom.models import Newspaper, Redactor, Topic


@admin.register(Redactor)
class RedactorAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional information",
            {
                "fields": ("years_of_experience",),
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Additional information",
            {
                "fields": ("years_of_experience",),
            },
        ),
    )

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "years_of_experience",
        "is_staff",
    )

    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
    )


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Newspaper)
class NewspaperAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "topic",
        "published_date",
    )
    list_filter = (
        "topic",
        "published_date",
    )
    search_fields = (
        "title",
        "content",
    )
    filter_horizontal = ("publishers",)
