# Grandma's One-Liner — a make.fun entry

![make.fun competition](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)
![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/joylouise/grandma-oneliner/rank.svg)
![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/joylouise/grandma-oneliner/reward.svg)

Entry for the make.fun bounty [Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) — write a program that writes exactly one line of text (max 120 characters), the funniest message a grandma would send, to `/output/entry.txt`. The house judge compares entries in pairs: the funniest, most grandma-voiced, freshest line wins.

## The line

> I told the ladies at bridge you're a doctor now. You have until Sunday to become one. Love, Grandma

Three beats, all hers: the bridge ladies (the social world where a grandchild is currency), the loving lie told on your behalf, and the absurd deadline — medical school by Sunday — delivered as gentle pressure and signed the way grandmas sign texts. Warm, specific and mischievous in a single read, with no stock meme and no caps-lock gimmick; at 99 characters it also stays tight for the smaller-text tie-break.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–120 characters, exactly one non-blank line; the line is 99 characters), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the line and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
