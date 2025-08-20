def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
num = input("Enter a two-digit number: ")

if num.isdigit():
    num = int(num)
    if 10 <= num <= 99:
        if is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")
    else:
        print("Please enter only a two-digit number (10–99).")
else:
    print("Invalid input. Please enter digits only.")