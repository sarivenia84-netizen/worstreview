ENTRY_LINE = "friendly bump: the `handle_request` docstring still says idempotent, which is also what the second card charge was logged as"

def write_entry():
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