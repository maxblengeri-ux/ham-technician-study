#!/usr/bin/env python3
"""Tiny Morse code trainer: encode, decode, and a practice mode."""
import random
import sys

CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    "?": "..--..", "/": "-..-.", ".": ".-.-.-", ",": "--..--",
}
REVERSE = {v: k for k, v in CODE.items()}


def encode(text):
    """Letters are separated by a space, words by ' / '."""
    words = []
    for word in text.upper().split():
        words.append(" ".join(CODE[ch] for ch in word if ch in CODE))
    return " / ".join(words)


def decode(morse):
    words = []
    for word in morse.strip().split(" / "):
        words.append("".join(REVERSE.get(sym, "?") for sym in word.split()))
    return " ".join(words)


def practice(rounds=5):
    """Show a random letter or digit as dots and dashes; you type it back."""
    score = 0
    for _ in range(rounds):
        answer = random.choice(list(CODE.keys()))
        guess = input(f"What is {CODE[answer]} ?  ").strip().upper()
        if guess == answer:
            score += 1
            print("Nice!")
        else:
            print(f"Nope, that was {answer}.")
    print(f"Score: {score}/{rounds}")


def main(argv):
    if len(argv) >= 3 and argv[1] == "encode":
        print(encode(" ".join(argv[2:])))
    elif len(argv) >= 3 and argv[1] == "decode":
        print(decode(" ".join(argv[2:])))
    elif len(argv) >= 2 and argv[1] == "practice":
        practice(int(argv[2]) if len(argv) > 2 else 5)
    else:
        print("usage: morse.py encode TEXT | decode MORSE | practice [ROUNDS]")


if __name__ == "__main__":
    main(sys.argv)
