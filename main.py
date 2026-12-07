import os

# One-sentence office-life joke, under 200 characters.
JOKE = "My manager praised my 'work-life balance,' which is corporate for 'you stopped replying after 6,' so now I reply at 9 to keep the praise coming."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
