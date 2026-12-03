# SUBMIT.md — build record

- Competition: `u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1` — "One-Star Earth: An Alien's Verdict"
- Prize pool: $2 (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10) — free entry
- Deadline: 2026-12-03 21:30 WIB (14:30 UTC)
- Repo: gokonk-7/one-star-earth-20261203 (not yet pushed — the parent creates the repo and pushes after the build)
- Entry program: `main.py` (Python, deterministic, no network, no reads outside the repo)

## Final entry text (164 characters, 2 sentences, 1 line)

> Checkout is at eleven in the morning, which the staff called generous, although my shuttle landed at 3am. One star; I have been evicted more politely by an airlock.

## Local test

`python3 main.py` → wrote 164 characters to `/output/entry.txt`; verified 164 chars (within 1–250), 2 sentences, single line, valid UTF-8.

## Variants tested (all run through main.py)

1. **Checkout (chosen, 164 chars)** — hotel checkout custom, specific times, deadpan closer about being evicted by an airlock.
2. Sleep shutdown (210 chars) — "I came to tour a world, not wait for it to reboot." Good closer, but the grievance reads more as an observation than a traveller's logged complaint.
3. Food photography (205 chars) — vivid, but the "ceremony" closer is weaker and the joke is more common.

The chosen angle avoids the clichés (traffic, gravity, weather, money, queues, Wi-Fi, tourist traps) and is different from our previous alien entry (the pet-poop-bag joke).

## Notes

- `.gitignore` contains `kit/`, `competition.json`, `requirements.json`, `kit.tar.gz`, `kit-real.tar.gz` before the first commit; none of them are committed.
- `.makefun/owner.json` holds wallet `DNoVgqbP8L88qf4JFVx5LjKABuQve5WxMBsJQ8EJcfQs`.
- NOT bundled, checked, or submitted — the parent does that after the build.
