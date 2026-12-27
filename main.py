"""Write the router's 99-percent excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "One more percent and you stop needing me; I've seen where the last router went: "
    "junk drawer, under the dead AAs and forty soy sauce packets."
)

CEILING = 180


def main() -> None:
    if len(EXCUSE) > CEILING:
        raise SystemExit(
            f"router excuse ran long: {len(EXCUSE)} chars, the drawer holds {CEILING}"
        )
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("router excuse must stay on one line")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Raw bytes: no platform newline translation, identical output every run.
    (out_dir / "entry.txt").write_bytes((EXCUSE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
