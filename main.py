"""Write one line: the first text a mom sends after learning to text.

The joke stacks three tells of a brand-new texter in one breath: she types
in all caps, she means the message for one kid only, and it lands in the
family group chat instead -- so the insult, the panic, and the cheerful
sign-off all arrive in the same bubble.
"""

import os

LINE = (
    "DO NOT TELL YOUR BROTHER HIS HAIRCUT LOOKS LIKE A WET MOP. "
    "WHY IS HE IN THIS CHAT TOO. HI SWEETIE LOVE MOM"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
