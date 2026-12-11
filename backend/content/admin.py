from django.contrib import admin

from .models import CrewMember, Founder, Newsletter


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("title", "issue_date", "is_published", "updated_at")
    list_filter = ("is_published", "issue_date")
    search_fields = ("title",)
    ordering = ("-issue_date",)


@admin.register(CrewMember)
class CrewMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "role", "quote")
    ordering = ("order", "name")


@admin.register(Founder)
class FounderAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "role", "quote")
    ordering = ("order", "name")
