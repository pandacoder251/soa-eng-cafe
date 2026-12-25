from django.db import migrations


CATEGORIES = [
    ("Secretariat", 0),
    ("Tech Team", 1),
    ("Content Team", 2),
]

MEMBERS = {
    "Secretariat": [
        ("Ansh Gupta", "Coordinator", "Would I rather be feared or loved? Easy — both. I want people to be afraid of how much they love me.", ""),
        ("Omshree Dash", "Coordinator", "", ""),
        ("Ananya Roy Karmakar", "Tech Lead", "Whatever you do, at the crossroads, keep going forward.", ""),
        ("Abhijeet Dash", "Public Relations Executive", "Live on your own terms 🌸", ""),
        ("Akankshya Jena", "Content Executive", "Whatever happens, let it go, bro. We rock and roll 🤘 Viva la Vida 🍉✨️", ""),
        ("Samikshya Jena", "Public Relations Executive", "If your goals don't disrupt your current life cycle, they are too small.", ""),
        ("Pousali Dolai", "Creative Associate • Tech Team (Frontend)", "The world won't be kinder until you are towards yourself.", ""),
        ("Tanisha Chatterjee", "Content Lead (Graphic Designing)", "Before I learned to design with colors, my mother designed my world with love.", ""),
        ("Shobhini Upadhyay", "Public Relations Lead", "I once heard: you is kind, you is smart, you is important. And it's never the destination, it's just the journey and the people that matter. If you think you reached your destination — nope, the final destination is death. So never stop. And I love you all.", ""),
        ("Prapti Prayashi Sahoo", "Public Relations Lead", "Some silences are not empty; they are replete with thoughts that language cannot adequately articulate.", ""),
    ],
    "Tech Team": [
        ("Pranjal Choudhury", "Frontend Developer", "As you sow, so shall you reap.", ""),
        ("Shubham Kumar", "Frontend Developer", "The things we do, do things to us.", ""),
        ("Ayush Sharma", "Ex-Contributor", "Special thanks from the SEC Tech Team to our former member.", ""),
    ],
    "Content Team": [
        ("Sriya Sahoo", "Content Team Member", "Remember, you're the one who can fill the world with sunshine.", ""),
        ("Aishee Mukhopadhyay", "Content Team Member", "Look like an innocent flower, but be the serpent under it.", "William Shakespeare"),
        ("Aratrika Chaudhury", "Content Team Member", "Stars shine the brightest on the darkest nights.", ""),
        ("Ayush Anshuman", "Content Team Member", "We were born to inherit the stars.", ""),
        ("Gracy Singh", "Content Team Member", "Every sunrise is life's gentle reminder that no setback is final, and every day offers another chance to become better than yesterday.", ""),
        ("Ishika Bhowmik", "Content Team Member", "You are what you love.", "Taylor Swift, Daylight"),
        ("Navneet Sahu", "Content Team Member", "यत् भावो – तत् भवति।", ""),
        ("P. Sai Laxmi", "Content Team Member", "Be yourself, everyone else is already taken.", ""),
        ("Puspanjali Nayak", "Content Team Member", "If there is a will, there is a way.", ""),
        ("Reet Fogla", "Content Team Member", "Stay humble enough to learn, patient enough to grow, and determined enough to succeed. Either it's now or never.", ""),
        ("Sovam Das Mohapatra", "Content Team Member", "If you're not at the table, you're on the menu.", ""),
        ("Sunil Kumar Pradhan", "Content Team Member", "If you see something is wrong and you choose to keep quiet, you are a criminal.", "Che Guevara"),
        ("Tanzeela Taskeen", "Content Team Member", "A winner is a dreamer who never gives up.", ""),
        ("Roshni", "Content Team Member", "Consistency is the key!!", ""),
        ("Arnnab Pattanaik", "Content Team Member", "You are not what you think you are. You are not what others think you are. You are what you think others think you are.", ""),
        ("Onxy Amruta Padhi", "Content Team Member", "You’re as rare as it comes, a beautiful soul with a heart as precious as gold.", ""),
        ("Amogh Anand", "Content Team Member", "Wherever you go, no matter what the weather, always bring your own sunshine.", ""),
        ("Harshit Gupta", "Content Team Member", "The greatest thing in the world is to know how to belong to oneself.", "Michel de Montaigne"),
        ("Owais Ahmad", "Content Team Member", "Fall in love with life, and every evening will feel special.", ""),
        ("Arani Roy", "Content Team Member", "I'm not a humanitarian, I'm a hell-raiser.", "Mother Jones"),
        ("Siddhita Maji", "Content Team Member", "Be soft like the sea, wild like the volcano and powerful like nature itself.", ""),
        ("Adyasha Bhatta", "Content Team Member", "Excellence at soul.", ""),
        ("Manaswi Kumari", "Content Team Member", "We've got both light and darkness within us; what matters is the part we choose to act on. That's who we really are.", ""),
        ("Pranjal Verma", "Content Team Member", "How can I accept a limited definable self, when I feel, in me, all possibilities?", "Anaïs Nin"),
        ("Tamanna Patra", "Content Team Member", "The problem of pain is that I cannot feel my father’s, and he cannot feel mine. This, I suppose, is also the essential mercy of pain.", "Eula Biss"),
        ("Niyati", "Content Team Member", "Carpe diem.", ""),
        ("Harshita Jyoti Deshmukh", "Content Team Member", "Seek the light ere thou cast a shadow; weigh truth above the sudden whim.", ""),
    ],
}


def seed_team(apps, schema_editor):
    TeamCategory = apps.get_model("content", "TeamCategory")
    TeamMember = apps.get_model("content", "TeamMember")

    for category_name, category_order in CATEGORIES:
        category, _ = TeamCategory.objects.update_or_create(
            name=category_name,
            defaults={"display_order": category_order},
        )
        for member_order, (name, role, quote, quote_author) in enumerate(MEMBERS[category_name]):
            TeamMember.objects.update_or_create(
                category=category,
                name=name,
                defaults={
                    "role": role,
                    "quote": quote,
                    "quote_author": quote_author,
                    "display_order": member_order,
                    "is_active": True,
                },
            )


def unseed_team(apps, schema_editor):
    TeamCategory = apps.get_model("content", "TeamCategory")
    TeamCategory.objects.filter(name__in=[name for name, _ in CATEGORIES]).delete()


class Migration(migrations.Migration):
    dependencies = [("content", "0013_teamcategory_teammember")]

    operations = [migrations.RunPython(seed_team, unseed_team)]
