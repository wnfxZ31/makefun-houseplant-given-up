"""Watered Like a Rumor: one line from a houseplant that gave up.

Craft notes: the plant's resignation needs a specific grievance,
not generic sadness about sunlight. Being watered like a rumor -
rarely, and only when someone else brings it up - is exactly how a
neglected houseplant survives: a guest remarks that it looks dry,
the owner feels briefly guilty, and then the schedule forgets it
again for another month. The closing downgrade, from beloved plant
to mere roommate of the windowsill, is the quiet final surrender
the brief asks for. The plant is not angry anymore, which is
sadder and funnier than anger. Drafts threatening to drop leaves
on the carpet were cut; a plant that has truly given up does not
make threats, it updates its relationship status.
"""

import os
import stat

LINE = (
    "I've given up: you water me like a rumor \u2014 rarely, and "
    "only when someone else mentions it \u2014 so the windowsill "
    "and I are just roommates now."
)
LIMIT = 160


def main() -> None:
    # The brief caps the plant's line at 160 characters, one line.
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as another user.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


if __name__ == "__main__":
    main()
