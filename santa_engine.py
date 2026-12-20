import random
from collections.abc import Mapping, Iterable


def generate_assignments(
    participants: Iterable[str],
    exclusions: Mapping[str, Iterable[str]] | None = None,
) -> dict[str, str]:
    """
    Generate a valid Secret Santa assignment.

    Rules:
    - Nobody can draw themselves.
    - Each recipient is assigned exactly once.
    - Excluded giver-recipient pairs are forbidden.
    - Every participant gives and receives exactly one gift.
    """

    names = [name.strip() for name in participants]

    if len(names) < 2:
        raise ValueError("At least two participants are required.")

    if any(not name for name in names):
        raise ValueError("Participant names cannot be empty.")

    normalized = [name.casefold() for name in names]

    if len(set(normalized)) != len(normalized):
        raise ValueError("Participant names must be unique.")

    exclusion_rules = exclusions or {}
    name_lookup = {name.casefold(): name for name in names}

    forbidden = {}

    for giver, recipients in exclusion_rules.items():
        giver_key = giver.strip().casefold()

        if giver_key not in name_lookup:
            raise ValueError(f"Unknown participant in exclusions: {giver}")

        forbidden[giver_key] = {
            recipient.strip().casefold()
            for recipient in recipients
        }

        unknown = forbidden[giver_key] - set(name_lookup)

        if unknown:
            raise ValueError(
                f"Unknown excluded participant(s) for {giver}: "
                f"{', '.join(sorted(unknown))}"
            )

    eligible = {}

    for giver in names:
        giver_key = giver.casefold()

        eligible[giver] = [
            recipient
            for recipient in names
            if recipient.casefold() != giver_key
            and recipient.casefold()
            not in forbidden.get(giver_key, set())
        ]

        if not eligible[giver]:
            raise ValueError(
                f"{giver} has no eligible recipients. "
                "Remove an exclusion."
            )

    # Backtracking with the most-constrained giver selected first.
    # This avoids invalid assignments and handles exclusion rules.
    assignment = {}
    used_recipients = set()

    def search():
        if len(assignment) == len(names):
            return True

        remaining = [
            giver for giver in names
            if giver not in assignment
        ]

        giver = min(
            remaining,
            key=lambda person: sum(
                recipient not in used_recipients
                for recipient in eligible[person]
            ),
        )

        candidates = [
            recipient
            for recipient in eligible[giver]
            if recipient not in used_recipients
        ]

        random.shuffle(candidates)

        for recipient in candidates:
            assignment[giver] = recipient
            used_recipients.add(recipient)

            if search():
                return True

            del assignment[giver]
            used_recipients.remove(recipient)

        return False

    if not search():
        raise ValueError(
            "No valid Secret Santa arrangement exists "
            "with these participants and exclusions."
        )

    return assignment


def regenerate_after_dropout(previous_assignments, remaining_participants, exclusions=None):
    """Create a valid new draw while maximizing unchanged assignments."""
    import random

    names = [name.strip() for name in remaining_participants]

    if len(names) < 2:
        raise ValueError("At least two participants are required.")

    if any(not name for name in names):
        raise ValueError("Participant names cannot be empty.")

    keys = [name.casefold() for name in names]
    if len(set(keys)) != len(keys):
        raise ValueError("Participant names must be unique.")

    lookup = dict(zip(keys, names))
    rules = {}

    for giver, recipients in (exclusions or {}).items():
        giver_key = giver.strip().casefold()
        if giver_key not in lookup:
            raise ValueError(f"Unknown participant in exclusions: {giver}")

        forbidden = {recipient.strip().casefold() for recipient in recipients}
        unknown = forbidden - set(lookup)
        if unknown:
            raise ValueError(f"Unknown excluded recipient: {next(iter(unknown))}")

        rules[giver_key] = forbidden

    eligible = {}
    for giver in names:
        giver_key = giver.casefold()
        eligible[giver] = [
            recipient for recipient in names
            if recipient.casefold() != giver_key
            and recipient.casefold() not in rules.get(giver_key, set())
        ]

        if not eligible[giver]:
            raise ValueError(f"No eligible recipient for {giver}.")

    old = {
        str(giver).strip().casefold(): str(recipient).strip().casefold()
        for giver, recipient in previous_assignments.items()
    }

    best_assignment = None
    best_preserved = -1
    assignment = {}
    used = set()

    def search(preserved):
        nonlocal best_assignment, best_preserved

        if preserved + sum(
            1 for giver in names
            if giver not in assignment
            and old.get(giver.casefold()) in {
                r.casefold() for r in eligible[giver]
            }
            and old.get(giver.casefold()) not in used
        ) < best_preserved:
            return

        if len(assignment) == len(names):
            if preserved > best_preserved:
                best_preserved = preserved
                best_assignment = assignment.copy()
            return

        remaining = [g for g in names if g not in assignment]

        giver = min(
            remaining,
            key=lambda g: sum(r not in used for r in eligible[g])
        )

        candidates = [r for r in eligible[giver] if r not in used]
        old_recipient = old.get(giver.casefold())

        random.shuffle(candidates)
        candidates.sort(key=lambda r: r.casefold() != old_recipient)

        for recipient in candidates:
            assignment[giver] = recipient
            used.add(recipient)

            search(
                preserved
                + int(recipient.casefold() == old_recipient)
            )

            used.remove(recipient)
            del assignment[giver]

    search(0)

    if best_assignment is None:
        raise ValueError("No valid Secret Santa arrangement exists for this group.")

    return best_assignment
