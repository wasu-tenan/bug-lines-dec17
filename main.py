# Self-incriminating bug subject: the mute button did exactly its job.
import os

LINE = (
    'Urgent: app muted Mom for 30 days after I tapped '
    '"Mute Mom for 30 days"; she has found my landline.'
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
