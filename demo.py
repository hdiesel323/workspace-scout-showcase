"""Detect newly observed workspace issues in fictional Git status snapshots."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    changed_files: int
    unresolved_merge: bool = False


def issues(snapshot):
    result = set()
    if snapshot.changed_files > 5:
        result.add("review change size")
    if snapshot.unresolved_merge:
        result.add("inspect merge conflict")
    return result


def report(previous, current):
    for name, state in sorted(current.items()):
        prior = issues(previous[name]) if name in previous else set()
        for issue in sorted(issues(state) - prior):
            yield f"{name} | {issue}"


if __name__ == "__main__":
    before = {"atlas": Snapshot(2), "dock": Snapshot(6), "relay": Snapshot(1)}
    now = {"atlas": Snapshot(7), "dock": Snapshot(8), "relay": Snapshot(1, True)}
    for alert in report(before, now):
        print(alert)
    print("Repeat alerts", len(list(report(now, now))), sep=" | ")
