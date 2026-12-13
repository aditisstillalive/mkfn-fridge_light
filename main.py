"""Fridge-light confession writer for the make.fun bounty
"Your Fridge Light Saw Everything at 3 A.M.".

Holds eight drafted lines, each tagged with the parts the judge brief asks
for (leftover, excuse, breakfast blame, final turn), checks every draft
against the gate (1-160 chars, not blank) and the brief, then writes the
chosen line to /output/entry.txt.
"""
import os
import sys

CAP = 160
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/output"

# Each draft takes a different angle on the same scene.
DRAFTS = [
    {   # the household chain: the blamed dog is guilty too
        "text": "I clicked on at 3:12: Gran's cold lasagna, fork in the pan, "
                "'just evening out the edge.' You'll blame the dog at breakfast. "
                "Fair. He did the other edge at 2:40.",
        "leftover": "Gran's cold lasagna", "excuse": "just evening out the edge",
        "blame": "the dog", "turn": "He did the other edge at 2:40",
    },
    {   # a child's labelled slice
        "text": "3:04, the slice of Maya's 7th birthday cake with her name on it: "
                "'it was already cut.' You'll blame the dog at breakfast. "
                "The dog is watching me, horrified.",
        "leftover": "Maya's 7th birthday cake", "excuse": "it was already cut",
        "blame": "the dog", "turn": "The dog is watching me, horrified",
    },
    {   # the roommate's labelled takeaway
        "text": "Dev's cold pad thai, the box marked DEV DO NOT: 'it expires tomorrow anyway.' "
                "You'll blame Dev's cat at breakfast. The cat's been on a diet since June.",
        "leftover": "cold pad thai", "excuse": "it expires tomorrow anyway",
        "blame": "Dev's cat", "turn": "The cat's been on a diet since June",
    },
    {   # the light as the one who pays
        "text": "Cold lasagna at 3:07, door open 11 minutes: 'just checking it's still good.' "
                "It was. You'll blame the dog. I'll get blamed for the electric bill.",
        "leftover": "Cold lasagna", "excuse": "just checking it's still good",
        "blame": "the dog", "turn": "I'll get blamed for the electric bill",
    },
    {   # the absent suspects
        "text": "Half the anniversary tiramisu, eaten with a teaspoon: 'just testing if it's set.' "
                "You'll blame the kids at breakfast. The kids are 34 and live in Leeds.",
        "leftover": "anniversary tiramisu", "excuse": "just testing if it's set",
        "blame": "the kids", "turn": "The kids are 34 and live in Leeds",
    },
    {   # the repeat offender
        "text": "Your wife's labelled cheesecake, 3:16 a.m.: 'I'll buy her another tomorrow.' "
                "You'll blame the dog at breakfast. You said that about the last two cheesecakes.",
        "leftover": "labelled cheesecake", "excuse": "I'll buy her another tomorrow",
        "blame": "the dog", "turn": "You said that about the last two cheesecakes",
    },
    {   # the witness pet
        "text": "Half of Dad's birthday cake, licked fork: 'it's basically just frosting.' "
                "Breakfast, you'll blame Biscuit. Biscuit sat here the whole time, judging you with me.",
        "leftover": "Dad's birthday cake", "excuse": "it's basically just frosting",
        "blame": "Biscuit", "turn": "judging you with me",
    },
    {   # the grief leftover
        "text": "Fourth night of the funeral ham: 'someone has to finish it.' "
                "You'll blame your brother at breakfast. He's been finishing it at 2 a.m.",
        "leftover": "the funeral ham", "excuse": "someone has to finish it",
        "blame": "your brother", "turn": "He's been finishing it at 2 a.m.",
    },
]

CHOICE = 0


def problems(draft):
    """Return what keeps a draft from meeting the gate and the brief."""
    text = draft["text"]
    found = []
    if not text.strip():
        found.append("blank")
    if len(text) > CAP:
        found.append(f"{len(text)} chars > {CAP}")
    if "\n" in text:
        found.append("more than one line")
    for part in ("leftover", "excuse", "blame", "turn"):
        if draft[part] not in text:
            found.append(f"{part} not in text")
    if not text.rstrip(".!?").endswith(draft["turn"].rstrip(".!?")):
        found.append("turn is not the final clause")
    if not text.endswith((".", "!", "?")):
        found.append("line stops mid-sentence")
    words = [w.strip(".,:;'?!") for w in text.split()]
    if not any(w in ("I", "I'll", "I'm", "me", "my") for w in words):
        found.append("not in the light's voice")
    return found


def main():
    for i, draft in enumerate(DRAFTS):
        issues = problems(draft)
        print(f"[{i}] {len(draft['text']):3d} {'ok' if not issues else '; '.join(issues)}", file=sys.stderr)
    entry = DRAFTS[CHOICE]
    assert not problems(entry), problems(entry)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry["text"])


if __name__ == "__main__":
    main()
