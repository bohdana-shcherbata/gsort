# gcd_tiling.py
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def minimal_equal_squares(width, height):
    side = gcd(width, height)
    count = (width // side) * (height // side)
    return side, count

if __name__ == "__main__":
    W, H = 640, 1680
    side, count = minimal_equal_squares(W, H)
    print(f"Поле {W}×{H}")
    print(f"Найбільша сторона квадрата (gcd): {side}")
    print(f"Мінімальна кількість однакових квадратів: {count}")
