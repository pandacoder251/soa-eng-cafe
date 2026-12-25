from django.db import migrations


def copy_team_members(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    TeamMember = apps.get_model("content", "TeamMember")

    for member in TeamMember.objects.all().select_related("category"):
        category_name = (member.category.name or "").strip().lower()
        if "secretariat" in category_name:
            category = "secretariat"
        elif "tech" in category_name:
            category = "tech"
        else:
            category = "content team"

        core_member = CoreMember.objects.filter(name=member.name, category=category).first()
        if core_member:
            continue

        CoreMember.objects.create(
            name=member.name,
            role=member.role,
            category=category,
            quote=member.quote or "",
            photo=member.photo or "",
            session="",
            order=member.display_order,
            is_active=member.is_active,
        )


class Migration(migrations.Migration):
    dependencies = [("content", "0016_teammember_photo")]

    operations = [
        migrations.RunPython(copy_team_members, migrations.RunPython.noop),
        migrations.DeleteModel(name="TeamMember"),
        migrations.DeleteModel(name="TeamCategory"),
    ]
