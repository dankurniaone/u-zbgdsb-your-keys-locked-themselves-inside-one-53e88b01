import os

LINE = (
    "Sorry, Omar, you chant 'keys, phone, wallet' every morning, "
    "so we stayed in the fruit bowl where you toss us to see if the chant worked without us."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
