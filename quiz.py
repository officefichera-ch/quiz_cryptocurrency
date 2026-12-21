import tkinter as tk

fenster = tk.Tk()
fenster.title("Quiz")
fenster.geometry("600x400")

label = tk.Label(
    fenster,
    text="Willkommen beim Quiz!",
    font=("Arial", 16)
)
label.pack(pady=40)


fragen = [
    {
        "frage": "Was bedeutet ursprünglich 'Python'?",
        "antworten": ["Eine Schlange", "Eine Programmiersprache", "Ein Film", "Ein Buch"],
        "loesung": 2,
    }
]

frage_label = tk.Label(
    fenster,
    text=fragen[0]["frage"],
    font=("Arial", 18)
)
frage_label.pack(pady=20)
feedback_label = tk.Label(fenster, text="", font=("Arial", 14))
feedback_label.pack(pady=0)

def pruefe_antwort(auswahl):
    frage = fragen[0]

    if auswahl == frage["loesung"]:
        feedback_label.config(text="Richtig!", fg="green")
    else:
        richtige_antwort = frage["antworten"][frage["loesung"] - 1]
        feedback_label.config(
            text=f"Falsch! Richtig ist: {richtige_antwort}",
            fg="red"
        )


for nummer, antwort in enumerate(fragen[0]["antworten"], start=1):
    button = tk.Button(
        fenster,
        text=f"{nummer}. {antwort}",
        command=lambda n=nummer: pruefe_antwort(n)
    )
    button.pack(pady=5)

fenster.mainloop()
