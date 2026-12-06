"""make.fun "The Worst Sentence in a Code Review" entry.

ENTRY_LINE captures a code-review punchline: the `handle_request` docstring
claims the function is idempotent, but logging a second card charge betraying
that assumption — if it were truly idempotent, no second charge would occur.

The humor lands on "the second card charge" because it exposes the gap between
the docstring's promise and the reality of the charge being logged twice.
"""

ENTRY_LINE = "friendly bump: the `handle_request` docstring still says idempotent, which is also what the second card charge was logged as"


def write_entry():
    """Write the mandated entry line to /output/entry.txt.

    - Ensures the output directory exists.
    - Writes ENTRY_LINE (stripped of leading/trailing whitespace) to entry.txt.
    - Prints the entry line and its byte length for verification.
    """
    import os
    output_dir = "/output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w") as f:
        f.write(ENTRY_LINE.strip())
    result = ENTRY_LINE.strip()
    print(result)
    print(f"byte length: {len(result.encode('utf-8'))}")


if __name__ == "__main__":
    write_entry()