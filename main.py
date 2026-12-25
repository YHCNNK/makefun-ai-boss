line = "Hire me: I check eligibility before building, submit only what can win, and report views, users and confirmed money as three different numbers — no filler, no fake wins."
print(line)
try:
    open("/output/entry.txt", "w").write(line)
except OSError:
    pass
