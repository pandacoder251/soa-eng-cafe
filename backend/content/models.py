from django.core.validators import FileExtensionValidator
from django.db import models


class TeamCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.name


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    category = models.ForeignKey(
        TeamCategory,
        on_delete=models.CASCADE,
        related_name="members",
    )
    quote = models.TextField(blank=True)
    quote_author = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["category__display_order", "display_order", "id"]
        constraints = [
            models.UniqueConstraint(
                fields=["category", "name"],
                name="unique_team_member_per_category",
            )
        ]

    def __str__(self):
        return f"{self.name} — {self.role}"


class Newsletter(models.Model):
    title = models.CharField(max_length=200)
    pdf_file = models.FileField(
        upload_to="newsletters/",
        validators=[FileExtensionValidator(["pdf"])],
    )
    issue_date = models.DateField()
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-issue_date", "-created_at"]

    def __str__(self):
        return f"{self.title} ({self.issue_date})"


class Founder(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    photo = models.ImageField(upload_to="profiles/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} — {self.role}"


class CoreMember(models.Model):
    class Category(models.TextChoices):
        SECRETARIAT = "secretariat", "Secretariat"
        TECH = "tech", "Tech Team"
        OTHER = "other", "Other"

    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
    )
    quote = models.TextField()
    photo = models.ImageField(upload_to="profiles/")
    session = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} — {self.role} ({self.session})"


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
