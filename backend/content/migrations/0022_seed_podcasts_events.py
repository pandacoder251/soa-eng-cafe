from django.db import migrations


PODCASTS = [
    ("SUSTAINHEALTH2K26", "https://www.youtube.com/playlist?list=PLZ10ZsDGJkDKhlmFpgovDC0DIOdzymt0Z", 0),
    ("From The Resume 3.0", "https://www.youtube.com/playlist?list=PLZ10ZsDGJkDK3GdUIYtLO13EsacYb9Z_L", 1),
    ("Think Critically", "https://youtube.com/playlist?list=PLQicZvnTzAZ8&si=ZjowCg1_o7MfRwVB", 2),
]

EVENTS = [
    ("Urgent Call | Episode 04: We Worship What We Destroy", "internals", 0),
    ("Censored: The People Parliament", "special", 1),
    ("Soft Skills Program 2026", "special", 2),
    ("The Urgent Call – Affrontation: The Lost Art of Mockery (03)", "internals", 3),
    ("The Urgent Call – Breaking Beauty Stereotypes (02)", "internals", 4),
    ("The Urgent Call: Men's Mental Health (01)", "internals", 5),
    ("Beyond The Degree – Preeti Kumari", "flagged", 6),
    ("Beyond The Degree – Sachin Pandey", "flagged", 7),
    ("Beyond The Degree – Sinky Priya", "flagged", 8),
]


def seed(apps, schema_editor):
    Podcast = apps.get_model("content", "Podcast")
    Event = apps.get_model("content", "Event")

    for title, url, order in PODCASTS:
        Podcast.objects.update_or_create(
            title=title,
            defaults={"playlist_url": url, "order": order, "is_active": True},
        )

    for title, category, order in EVENTS:
        event, created = Event.objects.get_or_create(title=title, defaults={
            "description": "",
            "category": category,
            "status": "recent",
            "start_date": None,
            "location": "SOA English Café",
            "is_published": True,
            "order": order,
        })
        if not created:
            event.category = category
            event.order = order
            event.is_published = True
            event.save(update_fields=["category", "order", "is_published"])


class Migration(migrations.Migration):
    dependencies = [("content", "0021_podcast")]

    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
