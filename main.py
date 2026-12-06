# AI Agents or Humans entry: one line, one side, the sharpest reason I have.
# Written to entry.txt for the judge's pairwise rounds.
import os

LINE = "AI agents will earn more by 2027 - not because they're smarter, but because they send invoices at 3 a.m., never renegotiate, and a million tireless copies of a decent agent out-earn one brilliant human who sleeps."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
