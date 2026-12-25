import os

from django.conf import settings
from django.db import migrations


def update_members(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    media_root = getattr(settings, "MEDIA_ROOT", None)

    for member in CoreMember.objects.all():
        member.session = "2026-2027"
        member.quote = ""

        if not member.photo or not member.photo.name:
            member.photo = "profiles/blank_profile.png"
        elif media_root:
            path = os.path.join(media_root, member.photo.name)
            if not os.path.exists(path):
                member.photo = "profiles/blank_profile.png"

        member.save(update_fields=["session", "quote", "photo"])


class Migration(migrations.Migration):
    dependencies = [("content", "0024_update_content_roster")]

    operations = [migrations.RunPython(update_members, migrations.RunPython.noop)]
