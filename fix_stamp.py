path = "IT405_A02_2310115-2.py"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

marker = "if __name__ == '__main__':"
idx = text.index(marker)

tail = (
    "if __name__ == '__main__':\n"
    "    verdict = True      # <- replace with what your code returned\n"
    "    witness = 'none'    # <- replace\n"
    "    print(stamp(STUDENT_NO, 2, E1, E2, verdict, witness))\n"
)

with open(path, "w", encoding="utf-8") as f:
    f.write(text[:idx] + tail)

print("Fixed IT405_A02_2310115-2.py successfully.")
