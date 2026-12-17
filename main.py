import os

# A modern job explained to Grandma in one sentence.
ENTRY = "I'm a prompt engineer, Grandma — I ask a robot questions politely until it does my homework and pretends I was clever."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
