#Importing the libraries
from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

#Creating the GUI window
root = Tk()
root.geometry('1100x320')
root.resizable(0, 0)
root['bg'] = 'skyblue'
root.title("Language Translator")

#Adding the widgets
Label(root, text = "Language Translator", font = "Arial 20 bold").pack()

# Input and Output Text Boxes
Label(root, text = "Enter Text", font = "Arial 13 bold", bg = "white smoke").place(x = 165, y = 90)
Input_text = Entry(root, width = 60)
Input_text.place(x = 30, y = 130)

Label(root, text = "Output", font = "Arial 13 bold" , bg = "white smoke").place(x = 780, y = 90)
output_text = Text(root, font = "Arial 10", height = 8, wrap = WORD, padx = 5, width = 50)
output_text.place(x = 650, y = 130)

# Language Selection Combobox
language = list(LANGUAGES.values())

destination_language = ttk.Combobox(root, values = language, width = 22)
destination_language.place(x = 130, y = 180)
destination_language.set("Choose Language")

# Translate Function
def Translate():
    translator = Translator()

    # Get selected language name and map back to its code
    lang_name = destination_language.get()
    lang_code = None
    for code, name in LANGUAGES.items():
        if name.lower() == lang_name.lower():
            lang_code = code
            break

    # Default to English if no valid language is selected
    if lang_code is None:  
        lang_code = "en"

    translated = translator.translate(
        text=Input_text.get(),
        dest=lang_code
    )
    output_text.delete(1.0, END)
    output_text.insert(END, translated.text)

# Translate Button
trans_btn = Button(root, text = "Translate", font = "Arial 13 bold", bg = "orange", pady = 5, command = Translate, activebackground = 'green')
trans_btn.place(x = 445, y = 180)

# Running the GUI
root.mainloop()