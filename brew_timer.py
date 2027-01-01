"""Pour-over coffee brew timer."""

import argparse
import time


def countdown(seconds, label):
    print(f"{label}: {seconds}s")
    for remaining in range(seconds, 0, -1):
        print(f"\r  {remaining:3d}s remaining", end="", flush=True)
        time.sleep(1)
    print("\r  done          ")


def main():
    parser = argparse.ArgumentParser(description="Pour-over coffee brew timer")
    parser.add_argument("--coffee", type=float, default=15, help="coffee dose in grams")
    parser.add_argument("--ratio", type=float, default=15, help="water-to-coffee ratio")
    args = parser.parse_args()

    water = args.coffee * args.ratio
    bloom = args.coffee * 2
    print(f"Coffee: {args.coffee}g, total water: {water:.0f}g")
    print(f"Bloom with {bloom:.0f}g water.")
    countdown(45, "Bloom")
    print(f"Pour the remaining {water - bloom:.0f}g slowly in circles.")
    countdown(75, "Pour")
    countdown(60, "Drawdown")
    print("Brew finished. Enjoy!")


if __name__ == "__main__":
    main()
