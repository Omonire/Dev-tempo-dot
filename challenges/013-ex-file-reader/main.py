from pathlib import Path


def read_file(file_path: Path) -> None:
    """Print every line in a UTF-8 text file."""
    try:
        with file_path.open("r", encoding="utf-8") as file:
            print(f"\n--- Contents of {file_path.name} ---")
            for line in file:
                print(line, end="")
            print("\n--- End of file ---")

    except FileNotFoundError:
        print(f"Error: '{file_path.name}' was not found.")
    except PermissionError:
        print(f"Error: permission denied while opening '{file_path.name}'.")
    except OSError as error:
        print(f"Error: could not read '{file_path.name}': {error}")


def main() -> None:
    # Keep the sample file beside this script, regardless of the
    # directory from which the program is launched.
    sample_file = Path(__file__).resolve().parent / "sample.txt"
    read_file(sample_file)


if __name__ == "__main__":
    main()
