from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0007_event_date_only"),
    ]

    operations = [
        migrations.AlterField(
            model_name="event",
            name="start_date",
            field=models.DateField(blank=True, null=True),
        ),
    ]
