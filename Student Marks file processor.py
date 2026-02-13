valid_count = 0
invalid_count = 0
total_marks = 0

try:
    lines = [
        "Rahul,80",
        "Anu,90",
        "Arjun,abc",
        "Riya,75"
    ]

    if not lines:
        raise Exception("File is empty.")

    for line in lines:
        try:
            parts = line.strip().split(",")

            if len(parts) != 2:
                raise Exception("Incorrect file format.")

            name = parts[0]
            marks = int(parts[1])

            print(f"Student: {name}, Marks: {marks}")

            total_marks += marks
            valid_count += 1

        except ValueError:
            print("Invalid marks value in record:", line.strip())
            invalid_count += 1

        except Exception:
            print("Incorrect format in record:", line.strip())
            invalid_count += 1

    if valid_count > 0:
        average = total_marks / valid_count
        print("\nAverage Marks:", average)

    print("Valid Records:", valid_count)
    print("Invalid Records:", invalid_count)

except Exception as e:
    print("Error:", e)
