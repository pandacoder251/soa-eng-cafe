from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0006_remove_coremember_team"),
    ]

    operations = [
        migrations.RenameField(
            model_name="event",
            old_name="start_at",
            new_name="start_date",
        ),
        migrations.AlterField(
            model_name="event",
            name="start_date",
            field=models.DateField(),
        ),
        migrations.AlterModelOptions(
            name="event",
            options={"ordering": ["order", "start_date"]},
        ),
    ]
