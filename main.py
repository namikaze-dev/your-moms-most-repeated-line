"""Your mom's most repeated line: the dinner-table double order.

The joke is that mom never gives one instruction at a time — she
stacks them. The line now opens on her most distinctive image, the
light switch and the whole street lit up by the living room, instead
of the generic "eat your rice before it gets cold" opener every mom
supposedly says. Only after that does the dinner order land: the rice
is getting cold and the chicken, apparently, has nowhere to be. One
sentence carries the whole ritual: the food police, the electricity
police, and the feeling that the whole street is somehow lit by your
living room. The program writes that one line to the entry file.
"""

import os

ENTRY = (
    "Turn off that light, we're not lighting up the whole street — "
    "now eat your rice, it's getting cold, and the chicken isn't "
    "going anywhere!"
)


def write_entry():
    """Write the line to /output/entry.txt (gate: 1-200 chars)."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
