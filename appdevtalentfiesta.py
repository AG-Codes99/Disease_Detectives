import tkinter as tk

# Data
diseases = {
    "Malaria": {
        "Symptoms": "Fever, chills, sweating",
        "Cause": "Mosquito bite",
        "Prevention": "Use nets, avoid stagnant water"
    },
    "Dengue": {
        "Symptoms": "High fever, rash, muscle pain",
        "Cause": "Mosquito bite",
        "Prevention": "Clean surroundings, repellents"
    },
    "Tuberculosis": {
        "Symptoms": "Cough, weight loss, fever",
        "Cause": "Bacteria (airborne)",
        "Prevention": "Cover mouth, proper treatment"
    },
    "Common Cold": {
        "Symptoms": "Sneezing, runny nose",
        "Cause": "Virus",
        "Prevention": "Wash hands, avoid contact"
    }
}

# Function to show data in label
def show_info(disease):
    data = diseases[disease]
    text.set(
        f"\n🦠 {disease}\n\n"
        f"Symptoms:\n{data['Symptoms']}\n\n"
        f"Cause:\n{data['Cause']}\n\n"
        f"Prevention:\n{data['Prevention']}"
    )

# App window
app = tk.Tk()
app.title("Disease Detective")
app.geometry("500x500")
app.configure(bg="#1e1e2f")  # dark background

# Title
title = tk.Label(
    app,
    text="🩺 Disease Detective",
    font=("Arial", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=10)

# Frame for buttons
frame = tk.Frame(app, bg="#1e1e2f")
frame.pack(pady=10)

# Buttons
for disease in diseases:
    btn = tk.Button(
        frame,
        text=disease,
        width=20,
        bg="#4CAF50",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        command=lambda d=disease: show_info(d)
    )
    btn.pack(pady=5)

# Output text area
text = tk.StringVar()
output = tk.Label(
    app,
    textvariable=text,
    bg="#2b2b3c",
    fg="white",
    wraplength=350,
    justify="left",
    font=("Arial", 10),
    padx=10,
    pady=10
)
output.pack(pady=15, fill="both", expand=True)

# Run app
app.mainloop()