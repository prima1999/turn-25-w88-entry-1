import os

PARTS = [
    "Day 1: spend $14 on squeegee, bucket, cloths and soap,",
    "$11 on flyers;",
    "knock 60 homes selling $35 outside-window cleans,",
    "book 2 a day for 6 days,",
    "$420 gross, paid same day;",
    "if none book by noon, pitch $20 car-interior cleans at offices.",
]

def main():
    text = " ".join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

if __name__ == "__main__":
    main()
