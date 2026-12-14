def is_prime(n):
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def first_primes(count):
    primes = []
    candidate = 2
    while len(primes) < count:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes


def primes_in_range(start, end):
    primes = []
    for candidate in range(max(start, 2), end + 1):
        if is_prime(candidate):
            primes.append(candidate)
    return primes


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập một số nguyên.")


def main():
    while True:
        print("""
BỘ CÔNG CỤ SỐ NGUYÊN TỐ
1. Kiểm tra một số
2. Tìm N số nguyên tố đầu tiên
3. Liệt kê và tính tổng trong một khoảng
0. Thoát""")
        choice = read_int("Lựa chọn: ")

        if choice == 0:
            break
        elif choice == 1:
            number = read_int("Nhập số cần kiểm tra: ")
            if is_prime(number):
                print(number, "là số nguyên tố.")
            else:
                print(number, "không phải là số nguyên tố.")
        elif choice == 2:
            count = read_int("Nhập N: ")
            if count < 0:
                print("N phải lớn hơn hoặc bằng 0.")
            else:
                print("Danh sách:", first_primes(count))
        elif choice == 3:
            start = read_int("Nhập số bắt đầu: ")
            end = read_int("Nhập số kết thúc: ")
            if start > end:
                print("Số bắt đầu phải nhỏ hơn hoặc bằng số kết thúc.")
            else:
                primes = primes_in_range(start, end)
                print("Danh sách:", primes)
                print("Tổng:", sum(primes))
        else:
            print("Vui lòng chọn 0, 1, 2 hoặc 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nĐã kết thúc chương trình.")
