def print_table(number: int, upto: int = 10) -> None:
    print(f"Multiplication Table for {number}")
    print("-" * 28)
    for i in range(1, upto + 1):
        print(f"{number} x {i} = {number * i}")


if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print_table(num)