fragen = [
    {
        "frage": "Wie viele Kontinente gibt es?",
        "antworten": ["5", "6", "7", "8"],
        "loesung": "3",
    },
    {
        "frage": "Welche Sprache wird in Brasilien gesprochen?",
        "antworten": ["Spanisch", "Portugiesisch", "Französisch", "Englisch"],
        "loesung": "2",
    },
    {
        "frage": "Wie viele Minuten hat eine Stunde?",
        "antworten": ["30", "45", "60", "100"],
        "loesung": "3",
    },
    {
        "frage": "Welches Tier ist ein Säugetier?",
        "antworten": ["Hai", "Delfin", "Pinguin", "Adler"],
        "loesung": "2",
    },
]

punkte = 0

print("Willkommen beim Quiz!")

for nummer, frage in enumerate(fragen, start=1):
    print(f"\nFrage {nummer}: {frage['frage']}")

    for antwort_nummer, antwort in enumerate(frage["antworten"], start=1):
        print(f"{antwort_nummer}. {antwort}")

    while True:
        eingabe = input("Deine Antwort (1-4): ")
        if eingabe in ("1", "2", "3", "4"):
            break
        print("Bitte gib eine Zahl von 1 bis 4 ein.")

    if eingabe == frage["loesung"]:
        print("Richtig!")
        punkte += 1
    else:
        richtige_nummer = frage["loesung"]
        richtige_antwort = frage["antworten"][int(richtige_nummer) - 1]
        print(f"Falsch! Richtig ist: {richtige_nummer}. {richtige_antwort}")

print(f"\nDu hast {punkte} von {len(fragen)} Punkten erreicht.")
