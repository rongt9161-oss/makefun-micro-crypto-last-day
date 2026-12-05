import os

# Entry for make.fun: The Headline From Crypto's Last Day.
# The brief: one newspaper headline from crypto's last day, judged pairwise
# on funniest + sharpest, in a real headline voice. The pick of three
# drafts: it uses the classic "reached for comment" newspaper construction
# and lands the community's own deadpan catchphrase as the kicker: even at
# $0.00, the holders are, as ever, "still early".
# Writes the line to /output/entry.txt.
LINE = "Bitcoin Flatlines at $0.00 on Crypto's Final Day; Hodlers, Reached for Comment, Insist They Are 'Still Early'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
