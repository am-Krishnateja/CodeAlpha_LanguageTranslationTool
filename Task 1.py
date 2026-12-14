
import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

def translate_text():
    text = input_box.get("1.0", tk.END).strip()

    source = source_language.get()
    target = target_language.get()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    if source == target:
        messagebox.showwarning(
            "Warning",
            "Please select different languages."
        )
        return

    try:
        translator = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        )

        result = translator.translate(text)

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)

    except Exception as e:
        messagebox.showerror(
            "Translation Error",
            f"Actual Error: {e}"
        )
        print("Translation Error:", e)



def clear_text():
    input_box.delete("1.0", tk.END)
    output_box.delete("1.0", tk.END)


root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x550")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 20, "bold")
)
heading.pack(pady=20)

tk.Label(root, text="Enter your text:").pack()

input_box = tk.Text(root, height=6, width=60)
input_box.pack(pady=10)

language_frame = tk.Frame(root)
language_frame.pack(pady=10)

tk.Label(language_frame, text="Source Language").grid(
    row=0, column=0, padx=20
)

tk.Label(language_frame, text="Target Language").grid(
    row=0, column=1, padx=20
)

source_language = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly"
)
source_language.set("English")
source_language.grid(row=1, column=0, padx=20)

target_language = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly"
)
target_language.set("Tamil")
target_language.grid(row=1, column=1, padx=20)

tk.Button(
    root,
    text="Translate",
    command=translate_text,
    width=20
).pack(pady=10)

tk.Label(root, text="Translated Text:").pack()

output_box = tk.Text(root, height=6, width=60)
output_box.pack(pady=10)

tk.Button(
    root,
    text="Clear",
    command=clear_text,
    width=20
).pack(pady=10)

root.mainloop()
