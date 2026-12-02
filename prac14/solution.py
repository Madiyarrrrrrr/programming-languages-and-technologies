
def calculate(a, b, operation):
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("Некорректное первое число")

    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise ValueError("Некорректное второе число")

    operation = operation.strip()

    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ValueError("На ноль делить нельзя!")
        return a / b
    else:
        raise ValueError("Неизвестная операция!")


if __name__ == "__main__":
    print("===== КАЛЬКУЛЯТОР =====")

    try:
        a = float(input("Введите первое число: "))
        operation = input("Введите операцию (+, -, *, /): ")
        b = float(input("Введите второе число: "))

        result = calculate(a, b, operation)

        print("Результат:", result)

    except ValueError as error:
        print("Ошибка:", error)
