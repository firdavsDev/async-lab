import hashlib


def cpu_work():
    data = b"x" * 10_000
    for _ in range(50_000):
        hashlib.sha256(data).digest()


def main():
    cpu_work()


if __name__ == "__main__":
    main()
