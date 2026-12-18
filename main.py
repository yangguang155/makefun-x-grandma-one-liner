"""make.fun entry: "Grandma's Funniest One-Liner".

The line is built like a real grandma text: report first, verdict
last. The numbers carry the setup -- a cousin posted 47 baby
photos, grandma liked 3 -- so her restraint is on the record
before she says anything. "He called: 'You mad?'" compresses the
cousin's wounded pride into a four-word scene, and "Sweetie" turns
the reply fully into her voice right before the punchline: "even
Jesus only needed one good picture." It lands in one read because
the comparison is exactly the one a grandma reaches for --
affectionate, a little ruthless, and impossible to argue with.
"""

import os

ENTRY = (
    "Your cousin posted 47 baby photos. I liked 3. He called: 'You mad?' "
    "Sweetie, even Jesus only needed one good picture."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
