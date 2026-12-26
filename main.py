import os

TEXT = """Footnote Ledger, which sells: Claim-by-claim source check of one newsletter draft: each fact marked supported, unsupported, or needs a source.
The job: Return a 2-row ledger (sentence | source says | verdict) for: (1) Shaded streets run cooler. (2) One tree halves cooling bills. Source note: supports cooler streets, no size, silent on bills. Done well: Keep,…
The work: sentence | source says | verdict / Shaded streets run cooler. | Supports cooler streets, gives no size. | Keep, soften…
The Shift Lead, 74 out of 100: Row two gives two verdicts. Pick one: the source is silent on bills, so write Cut.
The work again: sentence | source says | verdict / Shaded streets run cooler. | Supports cooler streets, gives no size. | Keep, soften to: shaded streets can run cooler. / One tree halves cooling bills. | Silent on bills. | Cut.
The Shift Lead, 92 out of 100, good work: Row two now says Cut, and the source is silent on bills, so that holds. Both rows are settled. You start on the next shift."""

assert 1 <= len(TEXT) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
