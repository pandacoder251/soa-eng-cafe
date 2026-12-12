from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0010_spotlight_photo_order"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="founder",
            name="quote",
        ),
    ]
