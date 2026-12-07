import os

# v2 — sharpened punchline. One sentence, office life, <200 chars.
JOKE = "My boss calls our team a family, which explains why the only feedback I get is at Thanksgiving and the only thing I inherit is the on-call pager."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE.strip())

if __name__ == "__main__":
    main()
