def secure_archive(file_name: str, r_w: str,
                   content: str) -> tuple[bool, str]:
    try:
        if r_w == "r":
            with open(file_name, "r") as f:
                data = f.read()
            return (True, data)
        elif r_w == "w":
            with open(file_name, "w") as f:
                f.write(content)
            return (True, 'Content successfully written to file')
        return (False, f"Invalid mode: {r_w}")
    except Exception as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(f"{secure_archive('/not/existing/file', 'r', '')}")
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(f"{secure_archive('/etc/master.passwd', 'r', '')}")
    print()
    print("Using 'secure_archive' to read from an regular file:")
    print(f"{secure_archive('secure_archive', 'r', '')}")
    print()
    print("Using 'secure_archive' to write from an regular file:")
    print(f"{secure_archive('secure_archive', 'w', '')}")


if __name__ == "__main__":
    main()
