![Workspace Scout project illustration](header.svg)

# Workspace Scout

**Three repositories changed. Only two need a new alert.**

Workspace Scout monitors development workspaces for changes worth investigating. This demo takes two fictional Git status snapshots and decides what to surface before any model would be called.

## A morning sweep

| Workspace | Previous observation | Current observation | New finding |
|---|---|---|---|
| atlas | 2 changed files | 7 changed files | Review change size |
| dock | 6 changed files | 8 changed files | None. Already flagged. |
| relay | 1 changed file | 1 changed file, unresolved merge | Inspect conflict |

Run from the repository root with Python 3.10 or newer. The demo uses the standard library and synthetic data. No accounts, network calls or dependencies to install.

```sh
python3 demo.py
```

```text
atlas | review change size
relay | inspect merge conflict
Repeat alerts | 0
```

Set the previous file count for `atlas` to 6. Its alert disappears because both snapshots now exceed the example threshold. The conflict in `relay` still appears.

## Why compare findings?

A file count can move while the underlying issue stays the same. The demo compares sets of findings per workspace, so a second identical sweep emits zero new alerts. An unresolved merge can trigger an alert even when the file count stays flat.

The five-file threshold is illustrative. A team could choose different policies for generated code or large migrations. In a real monitor, retain unresolved findings until cleared and distinguish a missing workspace from a clean one.

This example works entirely in memory. It reads no repositories, changes no files and calls no models. The real scanner and workspace inventory stay private.

---

[HD · More projects](https://github.com/hdiesel323#more-open-source-projects) · [futr.work](https://futr.work)
