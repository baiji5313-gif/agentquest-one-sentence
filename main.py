"""One Sentence to Grow AgentQuest - make.fun bounty entry."""

import os

ONE_SENTENCE = (
    "Turn every completed agent task into a shareable passport stamp, "
    "so users recruit friends to unlock the next quest together."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_SENTENCE)
    print(ONE_SENTENCE)


if __name__ == "__main__":
    main()
