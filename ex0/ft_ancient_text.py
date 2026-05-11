import sys


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 ft_ancient_text.py <filename>")
        return

    a = None
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        a = open(sys.argv[1])
        content = a.read()
        print()
        print(content)
        print()
        print(f"File {sys.argv[1]} closed.")
    except Exception as e:
        print(f"Error opening file {sys.argv[1]}: {e}")
    finally:
        if a is not None:
            a.close()


if __name__ == "__main__":
    main()
