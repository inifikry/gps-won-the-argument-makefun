import os

LINE = 'GPS keeps driving me home since I saved my house as "work" to win an argument with my wife'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
