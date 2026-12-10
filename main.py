import os

SENTENCE = (
    "Show a 'Day X of 7' progress bar on the AgentQuest check-in screen that "
    "unlocks a Streak badge on the seventh consecutive daily check-in, so every "
    "check-in reminds users how close the badge is and skipping a day costs "
    "them the streak."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
