
from django.core.validators import FileExtensionValidator
from django.db import models


class CoreMember(models.Model):
    class Category(models.TextChoices):
        SECRETARIAT = "secretariat", "Secretariat"
        TECH = "tech", "Tech Team"
        OTHER = "content team", "Core Member"

    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
    )
    quote = models.TextField(blank=True)
    photo = models.ImageField(upload_to="profiles/", blank=True)
    session = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} — {self.role} ({self.session})"


class Newsletter(models.Model):
    title = models.CharField(max_length=200)
    pdf_file = models.FileField(
        upload_to="newsletters/",
        validators=[FileExtensionValidator(["pdf"])],
    )
    thumbnail = models.ImageField(
        upload_to="newsletters/thumbnails/",
        blank=True,
    )
    issue_date = models.DateField()
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-issue_date", "-created_at"]

    def save(self, *args, **kwargs):
        if self.pk:
            previous_pdf = (
                type(self).objects.filter(pk=self.pk)
                .values_list("pdf_file", flat=True).first()
            )
            if previous_pdf and str(previous_pdf) != str(self.pdf_file):
                self.thumbnail = ""

        super().save(*args, **kwargs)

        if self.pdf_file and not self.thumbnail:
            try:
                from .pdf_thumbnail import generate_newsletter_thumbnail
                generate_newsletter_thumbnail(self)
            except Exception:
                pass

    def __str__(self):
        return f"{self.title} ({self.issue_date})"


class Founder(models.Model):
    name = models.CharField(max_length=120)
    photo = models.ImageField(upload_to="profiles/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Founder"
        verbose_name_plural = "Site Founder"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Event(models.Model):
    class Category(models.TextChoices):
        FLAGGED = "flagged", "Flagged Events"
        INTERNALS = "internals", "Internals"
        SPECIAL = "special", "Special"
        PODCASTS = "podcasts", "Podcasts"

    class Status(models.TextChoices):
        LIVE = "live", "Live"
        UPCOMING = "upcoming", "Upcoming"
        RECENT = "recent", "Recent"

    title = models.CharField(max_length=200)
    description = models.TextField()
    photo = models.ImageField(upload_to="events/", blank=True)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.SPECIAL,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.UPCOMING,
    )
    start_date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=200, default="SOA English Café")
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "start_date"]

    def __str__(self):
        return f"{self.title} ({self.status})"


class Podcast(models.Model):
    title = models.CharField(max_length=200)
    playlist_url = models.URLField(max_length=500)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Spotlight(models.Model):
    name = models.CharField(max_length=120)
    achievement = models.TextField()
    photo = models.ImageField(upload_to="spotlights/")
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "created_at"]

    def __str__(self):
        return self.name
