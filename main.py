ENTRY = "I typed 'ship it' with an extra 't' and opened 47 tabs before anyone could obey me."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
