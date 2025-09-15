import random
import tkinter as tk
from tkinter import messagebox


class NewsGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Breaking News Generator")
        self.root.geometry("500x500")

        # Data
        self.subjects = [
            "Imran Khan",
            "Hafiz",
            "Nawaz Shareef",
            "Lahore Cat",
            "A group of monkeys"
        ]
        self.actions = [
            "launches", 
            "cancels",
            "dances with",  
            "eats",
            "declares war on"
        ]
        self.places = [
            "at Red Fort", 
            "in Peshawar local train",
            "a plate of samosa chaat", 
            "inside Parliament",
            "Qissa Khwani Gate"
        ]

        # GUI Elements
        self.label = tk.Label(root, text="Click the button to generate news!", font=("Arial", 14), wraplength=450)
        self.label.pack(pady=30)

        self.generate_button = tk.Button(root, text="Generate Headline", command=self.generate_headline, font=("Arial", 12), bg="lightblue")
        self.generate_button.pack(pady=10)

        self.exit_button = tk.Button(root, text="Exit", command=self.exit_app, font=("Arial", 12), bg="tomato")
        self.exit_button.pack(pady=5)

    def generate_headline(self):
        subject = random.choice(self.subjects)
        action = random.choice(self.actions)
        place = random.choice(self.places)
        headline = f"BREAKING NEWS: {subject} {action} {place}!"
        self.label.config(text=headline)

    def exit_app(self):
        confirm = messagebox.askyesno("Exit", "Are you sure you want to quit?")
        if confirm:
            self.root.destroy()


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = NewsGeneratorApp(root)
    root.mainloop()
