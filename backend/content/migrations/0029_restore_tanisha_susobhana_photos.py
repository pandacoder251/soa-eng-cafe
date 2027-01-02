from django.db import migrations


PHOTOS = {
    "Tanisha Panda": "profiles/image.png",
    "Susobhana Mohanty": "profiles/Susobhana_Mohanty.jpg",
}


def restore_photos(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    for name, photo in PHOTOS.items():
        CoreMember.objects.filter(
            name=name,
            category="content team",
            photo__in=("", "profiles/blank_profile.png"),
        ).update(photo=photo)


class Migration(migrations.Migration):
    dependencies = [("content", "0028_alter_coremember_category")]

    operations = [migrations.RunPython(restore_photos, migrations.RunPython.noop)]
