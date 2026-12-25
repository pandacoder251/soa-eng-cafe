import json
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

from rest_framework import serializers
from django.urls import reverse

from .models import (
    CoreMember,
    Event,
    Founder,
    Newsletter,
    Podcast,
    Spotlight,
)


class NewsletterSerializer(serializers.ModelSerializer):
    pdf_url = serializers.SerializerMethodField()
    read_url = serializers.SerializerMethodField()
    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = Newsletter
        fields = [
            "id",
            "title",
            "pdf_url",
            "read_url",
            "thumbnail_url",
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

    def get_thumbnail_url(self, obj):
        if not obj.thumbnail:
            try:
                from .pdf_thumbnail import generate_newsletter_thumbnail

                generate_newsletter_thumbnail(obj)
            except Exception:
                return None
        if not obj.thumbnail:
            return None
        request = self.context.get("request")
        if request is None:
            return obj.thumbnail.url
        return request.build_absolute_uri(obj.thumbnail.url)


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
        if not obj.photo:
            return None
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


class EventSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    def get_photo_url(self, obj):
        if not obj.photo:
            return None
        request = self.context.get("request")
        if request is None:
            return obj.photo.url
        return request.build_absolute_uri(obj.photo.url)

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
            "photo_url",
            "order",
            "created_at",
            "updated_at",
        ]


class PodcastSerializer(serializers.ModelSerializer):
    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = Podcast
        fields = ["id", "title", "playlist_url", "thumbnail_url", "order", "is_active"]

    def get_thumbnail_url(self, obj):
        try:
            oembed_url = "https://www.youtube.com/oembed?format=json&url=" + quote(obj.playlist_url, safe="")
            request = Request(oembed_url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=4) as response:
                data = json.loads(response.read().decode("utf-8"))
            if data.get("thumbnail_url"):
                return data["thumbnail_url"]
        except Exception:
            pass

        try:
            request = Request(obj.playlist_url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(request, timeout=4) as response:
                html = response.read(350000).decode("utf-8", "ignore")
            match = re.search(r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', html, re.I)
            if match:
                return match.group(1).replace("&amp;", "&")
        except Exception:
            pass
        return None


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
        if not obj.photo:
            return None
        request = self.context.get("request")
        if request is None:
            return obj.photo.url
        return request.build_absolute_uri(obj.photo.url)
