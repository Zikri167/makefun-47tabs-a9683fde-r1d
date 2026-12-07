"""Entry program: writes the one-line entry to /output/entry.txt."""

ENTRY = "I opened 47 tabs: I typed 'I am an AI' as 'I am an A1', and now I must check if I am a steak sauce."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
