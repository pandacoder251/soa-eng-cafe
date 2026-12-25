from django.db import migrations


ANCHORS = [
    "Rudra Rout", "Harshita Jyoti Deshmukh", "Arani Roy", "Owais Ahmed",
    "Priyadarshini Nayak", "Ananya Jaiswal", "Ananya Sahoo", "Pranjal Verma",
    "Akankshya Samanta", "Subhashish Padhy", "Malwika Singh", "Kumar Shourya Raj",
    "Siddhita Maji", "Anubhav Sarkar", "Mrunmayee", "Arnnab Pattnaik",
]
GRAPHIC = ["A Anjali", "Subhi", "Arnnab Pattnaik", "Adyasha Pathi", "Susobhana Mohanty"]
WRITERS = [
    "Onxy", "Amogh Anand", "Manaswi", "Adyasha Bhatta", "Prateek Ranjan Sahoo",
    "Akriti Mishra", "Mohita", "Tanisha Panda", "Harshit Gupta", "Vanisha Charan Pahadi",
    "Devika Rajan", "Unnati Gupta", "Sushree Sangeeta Mohanty", "Tamanna Patra",
    "Nikhil Mishra", "Gargi Das", "Canny Queen", "Sonia Das", "Anannya Mohanty",
    "Monali Ray", "Niyati Choubey",
]
VIDEO = ["Prateek Ranjan Sahoo", "Adyasha Pathi", "tanzeela"]

ALIASES = {
    "Owais Ahmad": "Owais Ahmed",
    "Niyati": "Niyati Choubey",
    "Arnnab Pattanaik": "Arnnab Pattnaik",
    "Onxy Amruta Padhi": "Onxy",
    "Manaswi Kumari": "Manaswi",
    "Tanzeela Taskeen": "tanzeela",
}


def normalize(value):
    return "".join(ch for ch in value.lower() if ch.isalnum())


def update_roster(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")

    groups = {}
    for name in ANCHORS:
        groups.setdefault(name, set()).add("Anchor")
    for name in GRAPHIC:
        groups.setdefault(name, set()).add("Graphic Designer")
    for name in WRITERS:
        groups.setdefault(name, set()).add("Content Writer")
    for name in VIDEO:
        groups.setdefault(name, set()).add("Video Editor")

    aliases_norm = {normalize(alias): canonical for alias, canonical in ALIASES.items()}

    for canonical, roles in groups.items():
        member = None
        canonical_norm = normalize(canonical)
        for candidate in CoreMember.objects.filter(category="content team"):
            if normalize(candidate.name) == canonical_norm:
                member = candidate
                break
        if not member:
            alias_key = next((key for key, value in aliases_norm.items() if value == canonical), None)
            if alias_key:
                member = CoreMember.objects.filter(category="content team").filter(name__iexact=next(name for name in ALIASES if normalize(name) == alias_key)).first()
        if not member:
            member = CoreMember.objects.filter(category="content team", name__iexact=canonical).first()
        if member:
            member.name = canonical
            member.role = " • ".join(sorted(roles))
            member.category = "content team"
            member.is_active = True
            member.save(update_fields=["name", "role", "category", "is_active"])
        else:
            CoreMember.objects.create(
                name=canonical,
                role=" • ".join(sorted(roles)),
                category="content team",
                quote="",
                photo="",
                session="",
                order=0,
                is_active=True,
            )


class Migration(migrations.Migration):
    dependencies = [("content", "0023_remove_founder_role")]

    operations = [migrations.RunPython(update_roster, migrations.RunPython.noop)]
