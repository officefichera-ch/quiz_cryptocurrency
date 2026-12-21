import tkinter as tk

fragen = [
    {
        "frage": "Was bedeutet ursprünglich 'Python'?",
        "antworten": ["Eine Schlange", "Eine Programmiersprache", "Ein Film", "Ein Buch"],
        "loesung": "2",
    }
]

fenster = tk.Tk()
fenster.title("Quiz")
fenster.geometry("600x400")

label = tk.Label(
    fenster,
    text="Willkommen beim Quiz!",
    font=("Arial", 16)
)
label.pack(pady=40)

fenster.mainloop()