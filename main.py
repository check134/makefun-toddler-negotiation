LINE = "Dad, I saved yesterday's five more minutes in my piggy bank, so tonight I have ten and math says yes."

if __name__ == "__main__":
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
