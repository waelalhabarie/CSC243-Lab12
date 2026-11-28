def main():
    records = []

    try:
        with open("scores.txt") as file:
            for line in file:
                fields = line.strip().split(",")
                try:
                    score = int(fields[1])
                except (ValueError, IndexError):
                    continue  
                records.append([fields[0], score])
    except FileNotFoundError:
        print("File not found.")
        return

    for record in records:
        if record[0] == "Karim":
            print(record[1])
    print(len(records))

    kept = []
    for name, score in records:
        if name == "Nour":
            continue
        if name == "Maya":
            score = 88
        kept.append([name, score])

    with open("scores.txt", "w") as file:
        for name, score in kept:
            file.write(f"{name},{score}\n")

    with open("pass.txt", "w") as file:
        for name, score in kept:
            if score >= 60:
                file.write(name + "\n")

if __name__ == "__main__":
    main()
