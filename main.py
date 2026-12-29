import os

LINE = (
    "Sorry, Kate, we stayed in the chipped mug by the door where you "
    "always leave us, and for once we wanted to hear you rattle."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
