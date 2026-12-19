LINE = (
    "Sorry I am late — my neighbor's toddler hid my keys in the dog's water "
    "bowl, and the dog charged me one sausage for their return."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
