def add(a: float, b: float) -> float:
    return a + b


def classify_temperature(celsius: float) -> str:
    if celsius < 0:
        return "Kylmä"
    if celsius < 20:
        return "Viileä"
    if celsius < 30:
        return "Lämmin"
    return "Kuuma"


if __name__ == "__main__":
    print(classify_temperature(21))