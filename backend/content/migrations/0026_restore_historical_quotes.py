from django.db import migrations


QUOTES = {
    "Ansh Gupta": "Would I rather be feared or loved? Easy — both. I want people to be afraid of how much they love me.",
    "Ananya Roy Karmakar": "Whatever you do, at the crossroads, keep going forward.",
    "Abhijeet Dash": "Live on your own terms 🌸",
    "Akankshya Jena": "Whatever happens, let it go, bro. We rock and roll 🤘 Viva la Vida 🍉✨️",
    "Samikshya Jena": "If your goals don't disrupt your current life cycle, they are too small.",
    "Pousali Dolai": "The world won't be kinder until you are towards yourself.",
    "Tanisha Chatterjee": "Before I learned to design with colors, my mother designed my world with love.",
    "Shobhini Upadhyay": "I once heard: you is kind, you is smart, you is important. And it's never the destination, it's just the journey and the people that matter. If you think you reached your destination — nope, the final destination is death. So never stop. And I love you all.",
    "Prapti Prayashi Sahoo": "Some silences are not empty; they are replete with thoughts that language cannot adequately articulate.",
    "Pranjal Choudhury": "As you sow, so shall you reap.",
    "Shubham Kumar": "The things we do, do things to us.",
    "Ayush Sharma": "Special thanks from the SEC Tech Team to our former member.",
    "Sriya Sahoo": "Remember, you're the one who can fill the world with sunshine.",
    "Aishee Mukhopadhyay": "Look like an innocent flower, but be the serpent under it.",
    "Aratrika Chaudhury": "Stars shine the brightest on the darkest nights.",
    "Ayush Anshuman": "We were born to inherit the stars.",
    "Gracy Singh": "Every sunrise is life's gentle reminder that no setback is final, and every day offers another chance to become better than yesterday.",
    "Ishika Bhowmik": "You are what you love.",
    "Navneet Sahu": "यत् भावो – तत् भवति।",
    "P. Sai Laxmi": "Be yourself, everyone else is already taken.",
    "Puspanjali Nayak": "If there is a will, there is a way.",
    "Reet Fogla": "Stay humble enough to learn, patient enough to grow, and determined enough to succeed. Either it's now or never.",
    "Sovam Das Mohapatra": "If you're not at the table, you're on the menu.",
    "Sunil Kumar Pradhan": "If you see something is wrong and you choose to keep quiet, you are a criminal.",
    "Tanzeela Taskeen": "A winner is a dreamer who never gives up.",
    "Roshni": "Consistency is the key!!",
    "Arnnab Pattnaik": "You are not what you think you are. You are not what others think you are. You are what you think others think you are.",
    "Onxy Amruta Padhi": "You’re as rare as it comes, a beautiful soul with a heart as precious as gold.",
    "Amogh Anand": "Wherever you go, no matter what the weather, always bring your own sunshine.",
    "Harshit Gupta": "The greatest thing in the world is to know how to belong to oneself.",
    "Owais Ahmad": "Fall in love with life, and every evening will feel special.",
    "Arani Roy": "I'm not a humanitarian, I'm a hell-raiser.",
    "Siddhita Maji": "Be soft like the sea, wild like the volcano and powerful like nature itself.",
    "Adyasha Bhatta": "Excellence at soul.",
    "Manaswi Kumari": "We've got both light and darkness within us; what matters is the part we choose to act on. That's who we really are.",
    "Pranjal Verma": "How can I accept a limited definable self, when I feel, in me, all possibilities?",
    "Tamanna Patra": "The problem of pain is that I cannot feel my father’s, and he cannot feel mine. This, I suppose, is also the essential mercy of pain.",
    "Niyati": "Carpe diem.",
    "Harshita Jyoti Deshmukh": "Seek the light ere thou cast a shadow; weigh truth above the sudden whim.",
}


def restore_quotes(apps, schema_editor):
    CoreMember = apps.get_model("content", "CoreMember")
    aliases = {
        "Niyati": "Niyati Choubey",
        "Arnnab Pattanaik": "Arnnab Pattnaik",
        "Onxy Amruta Padhi": "Onxy",
        "Manaswi Kumari": "Manaswi",
        "Owais Ahmad": "Owais Ahmed",
    }
    for name, quote in QUOTES.items():
        target = aliases.get(name, name)
        CoreMember.objects.filter(name__iexact=target, quote="").update(quote=quote)


class Migration(migrations.Migration):
    dependencies = [("content", "0025_coremember_blank_profiles_and_session")]

    operations = [migrations.RunPython(restore_quotes, migrations.RunPython.noop)]
