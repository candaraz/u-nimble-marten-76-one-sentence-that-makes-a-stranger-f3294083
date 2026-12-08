from pathlib import Path

ENTRY = (
    "When rain trapped us under the bakery awning, the old man beside me "
    "split his warm roll, gave me the bigger half, and promoted me "
    "to co-owner of the dry corner."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
