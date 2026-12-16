from django.db import migrations, models


SECRETARIAT_ROLES = {
    "Coordinator",
    "Content Executive Lead",
    "Public Relations Executive Lead",
    "Technical Lead",
    "Public Relations Lead",
    "Content Lead",
    "Creative Associate",
    "Campus Representative",
}


def assign_categories(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    for member in CoreMember.objects.all():
        role = member.role.strip().lower()
        if member.role in SECRETARIAT_ROLES:
            member.category = "secretariat"
        elif (
            "frontend" in role
            or "backend" in role
            or "ex-contributor" in role
            or "excontributor" in role
        ):
            member.category = "tech"
        else:
            member.category = "other"
        member.save(update_fields=["category"])


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0011_remove_founder_quote"),
    ]

    operations = [
        migrations.AddField(
            model_name="coremember",
            name="category",
            field=models.CharField(
                choices=[
                    ("secretariat", "Secretariat"),
                    ("tech", "Tech Team"),
                    ("other", "Other"),
                ],
                default="other",
                max_length=20,
            ),
        ),
        migrations.RunPython(assign_categories, migrations.RunPython.noop),
    ]
