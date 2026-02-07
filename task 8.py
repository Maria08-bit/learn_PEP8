def validate_age(age):
    if age >= 0 and age <= 150:
        if age < 18:
            return "minor"
        elif age >= 18 and age < 65:
            return "adult"
        else:
            return "senior"
    else:
        return "invalid"


x = 10
y = 20
z = 30
if x < y and y < z:
    print("Increasing sequence")


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [n * n for n in numbers if n % 2 == 0]
odds = [n for n in numbers if n % 2 != 0]


def generate_data(n):
    return [i * 2 for i in range(n) if i > 0]


data = generate_data(100)
filtered = [x for x in data if x % 10 == 0]
