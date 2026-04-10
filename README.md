# Caesar Cipher Tool 🔐

This is a terminal-based Caesar Cipher encryption and decryption program written in Python.

The program allows users to encode or decode messages using a shift-based substitution cipher while preserving spaces, numbers, and special characters.

---

## Features

- Supports both encryption and decryption
- Handles uppercase/lowercase letters (converted to lowercase internally)
- Preserves spaces, numbers, and symbols
- Uses modular arithmetic to wrap alphabet shifts correctly
- Allows repeated use without restarting the program
- Clean function-based implementation

---

## How It Works

The Caesar Cipher shifts each letter in a message by a fixed number of positions in the alphabet.

Example:

Original: hello

Shift = 3

Encoded: khoor

Decoding reverses the process using the same shift value.

---

## Example Usage

Type 'encode' to encrypt, type 'decode' to decrypt:
encode

Type your message:
hello world

Type the shift number:
3

Here is the encoded result: khoor zruog

---

## Concepts Used

This project demonstrates understanding of:

- Python functions
- loops
- conditional logic
- string manipulation
- lists
- modular arithmetic
- user input handling
- reusable program structure

---

## How to Run

Make sure Python is installed, then run:
python caesar_cipher.py

---

## Tech Stack

Python (Beginner Level Project)
