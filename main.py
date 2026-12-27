"""make.fun Wi-Fi drops at 99 percent entry point.

MESSAGE is the excuse a Wi-Fi router gives when a download drops at 99 percent.
"""
import os


MESSAGE = "The last 1% went to the doorbell camera, which needed to see you carry in the package it already saw."


def main():
    assert len(MESSAGE) <= 180, f"MESSAGE too long: {len(MESSAGE)} chars"
    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(MESSAGE)


if __name__ == "__main__":
    main()