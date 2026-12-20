import os

LINE = (
    "hi it's me. the vet called me 'a little round' so i stress-ate "
    "your left shoe. unrelated: the squirrel owes me money. come home."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
