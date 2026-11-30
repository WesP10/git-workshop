# Facilitator notes

For whoever runs the session. New members can skip this file.

## Before the session

- [ ] Merge this `git-workshop` folder into `main` of [WesP10/electrical](https://github.com/WesP10/electrical).
- [ ] Collect the four GitHub usernames and add each as a collaborator with **Write** access (Settings → Collaborators). Without it they cannot push a branch.
- [ ] Ask everyone to install [Git](https://git-scm.com/install) and [Python 3](https://www.python.org/downloads/) beforehand. Installs are the slowest part of the room.
- [ ] Optional: protect `main` so it requires one approving review (Settings → Branches). It makes the "nothing reaches main without a review" rule real.
- [ ] Run `python launch.py` once yourself so you know what the board looks like.

## Suggested timing (about 75 minutes)

| Minutes | Part | Slides |
|---|---|---|
| 0 to 20 | Git and GitHub concepts | 1 to 13 |
| 20 to 30 | The terminal and our repo | 14 to 16 |
| 30 to 60 | Missions 1 to 6 | 17 to 24 |
| 60 to 75 | Bonus missions, wrap-up | 25 to 29 |

## Review buddies

Awan and Emily review each other. Kavya and Aaron review each other. If someone is absent, a lead takes their place as reviewer.

## What each mission teaches

| Mission | Concept |
|---|---|
| 0 | Installs, `git config` |
| 1 | `clone`, moving around in a terminal |
| 2 | Branches, the `dev-` naming rule |
| 3 | Editing a tracked file |
| 4 | `status`, `add`, `commit`, `push` |
| 5 | Pull requests and code review |
| 6 | `pull`, and why `main` on a laptop goes stale |
| Bonus A | Feature branches. Four people edit one file without a conflict |
| Bonus B | A real merge conflict, and how to resolve it |

## Things that usually go wrong

- **Push is rejected with a 403.** They are not a collaborator yet, or they signed in to the wrong GitHub account.
- **Someone edits on `main`.** Have them run `git checkout -b dev-name` before committing. The edits move with them.
- **Someone edits a teammate's crew file.** Good teaching moment: `git restore crew/thatfile.py` undoes it.
- **Bonus B, `git pull` complains about divergent branches.** The guide uses `git fetch origin` and `git merge origin/main` to avoid that prompt.

## Bug hunt answers

| Function | Bug | Fix |
|---|---|---|
| `mps_to_mph` | Multiplies by 3.6, which is km/h | Multiply by `2.23694` |
| `average` | Divides by `len(readings) + 1` | Divide by `len(readings)` |
| `is_overheating` | Uses `<` | Use `>` |
| `battery_percent` | Returns a fraction | Multiply by `100` |

## Resetting for the next cohort

Set the four fields in each crew file back to `"TODO"`, put the bugs back in `telemetry.py` (or `git revert` the fix commits), and set `POD_NAME` back to `"Unnamed Pod"`. To add or remove a seat, add or delete a file in `crew/`. `launch.py` picks up every file there.
