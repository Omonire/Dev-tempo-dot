# 013 EXTRA — File Reader

A small Python program that opens a text file in the project directory and prints all of its contents in the terminal.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run the program

From the repository root:

```bash
python challenges/013-ex-file-reader/main.py
```

Or move into this directory and run:

```bash
cd challenges/013-ex-file-reader
python main.py
```

## Files

- `main.py` — opens and reads the sample file, then prints each line.
- `sample.txt` — sample text containing multiple lines.

## How it works

- `Path(__file__).resolve().parent` locates the directory containing this script, so the sample file can be found even when the command is run from elsewhere.
- `open("r", encoding="utf-8")` opens the file in text read mode.
- `for line in file` reads the file line by line until the end, rather than stopping after the first line.
- `with` is a context manager: it closes the file automatically when the block finishes, including when an exception occurs.
- The exception handlers report missing files, permission problems, and other operating-system file errors.

To try the missing-file handler, temporarily rename or move `sample.txt`, run the program again, and then restore the filename.
