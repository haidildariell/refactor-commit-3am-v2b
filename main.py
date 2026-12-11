"""The 3 A.M. Refactor Commit Message, in One Line.

Writes the single-line entry to entry.txt inside the output directory.
The output directory comes from ENTRY_OUTPUT_DIR when set, else /output.
"""

import os

ENTRY_LINE = (
    "Collapsed the retry loop into one elegant line at 3am; "
    "it no longer retries, but the error messages are now beautifully easy to read."
)


def render_entry():
    """Return the entry text exactly as it should land on disk."""
    return ENTRY_LINE + "\n"


def write_entry(output_dir, text):
    """Write the rendered entry into output_dir and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return output_path


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    print(write_entry(output_dir, render_entry()))


if __name__ == "__main__":
    main()
