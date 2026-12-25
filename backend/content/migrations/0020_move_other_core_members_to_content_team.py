from django.db import migrations


def move_other_to_content_team(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    CoreMember.objects.filter(category="other").update(category="content team")


class Migration(migrations.Migration):
    dependencies = [("content", "0019_alter_coremember_category")]

    operations = [migrations.RunPython(move_other_to_content_team, migrations.RunPython.noop)]
