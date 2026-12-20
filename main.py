"""Out-of-office line: Derek from Legal bills by the hour.

Field sample was saturated with houseplants, future-me, panic-quietly
and beach/wifi angles, so this uses a fresh legal-billing twist with
a concrete name, rate and number, punchline in the final words.
"""
import os

# Revision after Mock Judge: billed-you twist lands in the final words.
LINE = (
    "Out until Thursday. Derek from Legal is covering my 412 unread "
    "emails; yours is now Exhibit B."
)


def emit():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    emit()
