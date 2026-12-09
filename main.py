#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "Your session has expired. Please log in again — your unsaved work has been promoted to a cautionary tale."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
