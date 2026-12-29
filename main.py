"""One-sentence excuse, spoken by the keys themselves.

The keys confess first, then give the ritual that drove them to hide,
and end on the evidence: they came home missing one of their own.
"""

import os

LINE = (
    "We hid, Priya: every Friday you lend us to your brother, and last "
    "time we came home smelling of his garage and missing the mailbox key."
)


def targets():
    # Judge path first, then the two fallbacks, each tried once.
    ordered = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    return list(dict.fromkeys(path for path in ordered if path))


def main():
    for folder in targets():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
