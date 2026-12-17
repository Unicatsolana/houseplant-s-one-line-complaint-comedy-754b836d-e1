# Houseplant's One-Line Complaint

One line, at most 160 characters: the text a houseplant sends after a
week without water.

Entry: "Day seven without water. You watered the fake plant Sunday.
I watched. Dying."

Why this line: the neglect is dated in the first sentence, then the
owner waters the one plant that cannot die while the real one watches.
"I watched" carries the guilt and the menace, and the one-word sign-off
lands the punchline the way a text message would.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py ./out      # writes ./out/entry.txt
```

`main.py` validates the entry is a single line of at most 160
characters with no leading or trailing whitespace before writing it.
