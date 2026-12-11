from django.core.validators import FileExtensionValidator
from django.db import models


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


class CrewMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    quote = models.TextField()
    photo = models.ImageField(upload_to="profiles/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} — {self.role}"


class Founder(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    quote = models.TextField()
    photo = models.ImageField(upload_to="profiles/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} — {self.role}"
