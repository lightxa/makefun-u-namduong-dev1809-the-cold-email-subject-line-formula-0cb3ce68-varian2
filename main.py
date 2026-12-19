from pathlib import Path

ENTRY = (
    "Formula: [Name], saw [public detail]; [peer company] "
    "cut [metric] [number] in [time]. Want the playbook?\n"
    "Example: Maya, saw Loopwork hiring Austin support; "
    "BrightCart cut ticket backlog 31% in 6 weeks. "
    "Want the playbook?"
)


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("entry.txt")
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
