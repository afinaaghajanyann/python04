import sys


def add_hashtag(string: str) -> str:
    lines = string.split('\n')
    final_str = ''

    for i in lines:
        if i:
            i = i + "#"
        final_str = final_str + i + '\n'

    return final_str


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 ft_ancient_text.py <filename>")
        return

    a = None
    file = None
    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        a = open(sys.argv[1])
        content = a.read()
        print()
        print(content)
        print()
        print(f"File {sys.argv[1]} closed.")
        print()
        print("Transform data:")
        print()
        content_up = add_hashtag(content)
        print(content_up)
        print()

        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        inp = sys.stdin.readline().strip()
        if inp == "":
            print("Not saving data.")
        else:
            print(f"Saving data to: {inp}")
            file = open(inp, "w")
            file.write(content_up)
            print(f"Data saved in file {inp}.")
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file {sys.argv[1]}: {e}\n")
    finally:
        if a is not None:
            a.close()
        if file is not None:
            file.close()


if __name__ == "__main__":
    main()
