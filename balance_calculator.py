"""NOVARO Game Balance Calculator.

A tiny command-line helper for estimating game economy progression.
No third-party dependencies are required.
"""

from math import ceil


def calculate_progression(target: int, reward: int, seconds_per_action: float = 0) -> dict:
    """Return the actions and time required to reach a target.

    Args:
        target: Desired amount of in-game currency.
        reward: Currency earned per action.
        seconds_per_action: Optional duration of one action in seconds.

    Raises:
        ValueError: If inputs are outside the supported range.
    """
    if target < 0:
        raise ValueError("Target must be zero or greater.")
    if reward <= 0:
        raise ValueError("Reward must be greater than zero.")
    if seconds_per_action < 0:
        raise ValueError("Seconds per action must be zero or greater.")

    actions = ceil(target / reward) if target else 0
    earned = actions * reward
    duration = actions * seconds_per_action

    return {
        "actions": actions,
        "earned": earned,
        "extra": earned - target,
        "duration_seconds": duration,
    }


def main() -> None:
    print("NOVARO Game Balance Calculator")
    print("------------------------------")
    try:
        target = int(input("Target currency amount: "))
        reward = int(input("Currency earned per action: "))
        seconds = float(input("Seconds per action (optional, enter 0 if unknown): "))
        result = calculate_progression(target, reward, seconds)

        print("\nResult")
        print(f"Actions needed: {result['actions']}")
        print(f"Total currency earned: {result['earned']}")
        print(f"Currency left over: {result['extra']}")
        if seconds > 0:
            print(f"Estimated time: {result['duration_seconds']:.1f} seconds")
    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
