from django.contrib import admin

from .models import (
    CoreMember,
    Event,
    Founder,
    Newsletter,
    Spotlight,
    TeamCategory,
    TeamMember,
)


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("title", "issue_date", "is_published", "updated_at")
    list_filter = ("is_published", "issue_date")
    search_fields = ("title",)
    ordering = ("-issue_date",)


@admin.register(Founder)
class FounderAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "role")
    ordering = ("order", "name")


@admin.register(TeamCategory)
class TeamCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order")
    ordering = ("display_order", "id")


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "category", "display_order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("name", "role", "quote", "quote_author")
    ordering = ("category__display_order", "display_order", "name")


@admin.register(CoreMember)
class CoreMemberAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "role",
        "category",
        "session",
        "order",
        "is_active",
        "updated_at",
    )
    list_filter = ("category", "session", "is_active")
    search_fields = ("name", "role", "quote", "session")
    ordering = ("order", "name")


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "status",
        "category",
        "start_date",
        "is_published",
        "updated_at",
    )
    list_filter = ("status", "category", "is_published")
    search_fields = ("title", "description", "location")
    ordering = ("order", "start_date")


@admin.register(Spotlight)
class SpotlightAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "is_published", "updated_at")
    list_filter = ("is_published",)
    search_fields = ("name", "achievement")
    ordering = ("order", "created_at")
