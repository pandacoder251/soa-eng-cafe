from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0009_spotlight"),
    ]

    operations = [
        migrations.AddField(
            model_name="spotlight",
            name="photo",
            field=models.ImageField(
                upload_to="spotlights/",
                default="spotlights/placeholder.jpg",
            ),
            preserve_default=False,
        ),
        migrations.AlterModelOptions(
            name="spotlight",
            options={"ordering": ["order", "created_at"]},
        ),
    ]
