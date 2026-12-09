import os

PARTS = [
    "When a retry can charge twice, ",
    "replay the exact webhook twice ",
    "in staging and assert ",
    "one ledger row per ",
    "idempotency key before ",
    "touching handler code.",
]


def entry_text():
    return "".join(PARTS) + "\n"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


def main():
    write_entry()
    print(entry_text(), end="")


if __name__ == "__main__":
    main()

