from rest_framework import serializers
from django.urls import reverse

from .models import (
    CoreMember,
    Event,
    Founder,
    Newsletter,
    Spotlight,
    TeamCategory,
    TeamMember,
)


class NewsletterSerializer(serializers.ModelSerializer):
    pdf_url = serializers.SerializerMethodField()
    read_url = serializers.SerializerMethodField()

    class Meta:
        model = Newsletter
        fields = [
            "id",
            "title",
            "pdf_url",
            "read_url",
            "issue_date",
            "created_at",
            "updated_at",
        ]

    def get_pdf_url(self, obj):
        request = self.context.get("request")
        if request is None:
            return obj.pdf_file.url
        return request.build_absolute_uri(obj.pdf_file.url)

    def get_read_url(self, obj):
        request = self.context.get("request")
        path = reverse("newsletter-read", args=[obj.pk])
        if request is None:
            return path
        return request.build_absolute_uri(path)


class ProfileSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    class Meta:
        fields = [
            "id",
            "name",
            "role",
            "quote",
            "photo_url",
            "order",
        ]

    def get_photo_url(self, obj):
        request = self.context.get("request")
        if request is None:
            return obj.photo.url
        return request.build_absolute_uri(obj.photo.url)


class FounderSerializer(ProfileSerializer):
    class Meta(ProfileSerializer.Meta):
        model = Founder
        fields = [
            "id",
            "name",
            "role",
            "photo_url",
            "order",
        ]


class CoreMemberSerializer(ProfileSerializer):
    class Meta(ProfileSerializer.Meta):
        model = CoreMember
        fields = [
            "id",
            "name",
            "role",
            "category",
            "quote",
            "photo_url",
            "session",
            "order",
        ]


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ["id", "name", "role", "quote", "quote_author", "display_order"]


class TeamCategorySerializer(serializers.ModelSerializer):
    members = TeamMemberSerializer(many=True, read_only=True, source="active_members")

    class Meta:
        model = TeamCategory
        fields = ["id", "name", "display_order", "members"]


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "category",
            "status",
            "start_date",
            "location",
            "order",
            "created_at",
            "updated_at",
        ]


class SpotlightSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    class Meta:
        model = Spotlight
        fields = [
            "id",
            "name",
            "achievement",
            "photo_url",
            "order",
            "created_at",
            "updated_at",
        ]

    def get_photo_url(self, obj):
        request = self.context.get("request")
        if request is None:
            return obj.photo.url
        return request.build_absolute_uri(obj.photo.url)
