# Language Translator

A simple GUI application for translating text between languages using Google Translate.

## Features

- Translate text from one language to another.
- Select the target language from a dropdown menu.
- User-friendly interface built with Tkinter.

## Requirements

- Python 3.x
- tkinter
- googletrans==4.0.0rc1

## Installation

1. Install the required packages:
    ```
    pip install -r requirements.txt
    ```

2. Run the application:
    ```
    python Translator.py
    ```

## Usage

- Enter the text you want to translate.
- Select the target language from the dropdown.
- Click "Translate" to see the translated text.

## Screenshots

### Initial GUI
![Initial GUI](Output Images/Intial User Interface.png)

### English → Hindi
![English to Hindi](Ouput Images/English to Hindi.png)

### Hindi → Telugu
![Hindi to Telugu](Ouput Images/Hindi to telugu.png)

## Notes

- Internet connection is required for translation.
- The application uses the Google Translate API via the `googletrans` library.
