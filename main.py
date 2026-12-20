#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Aftermath (u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
The Wi-Fi dies and suddenly it is 1847: I have spoken to my family, finished a book, and stared into the distance like a man with land.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
