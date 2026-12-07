import os

# v3 — sharper, more original: ironic work-life-balance twist. One sentence, <200 chars.
JOKE = "My company sent around a work-life balance survey at 11 p.m. that was due by 7 a.m."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE.strip())

if __name__ == "__main__":
    main()
