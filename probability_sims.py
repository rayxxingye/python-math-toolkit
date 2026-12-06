import random
import math


def simulate_birthday_paradox(group_size: int, trials: int = 20_000) -> float:
    """Estimates probability that at least 2 people in a group share a birthday."""
    matches = 0
    for _ in range(trials):
        birthdays = [random.randint(1, 365) for _ in range(group_size)]
        if len(birthdays) != len(set(birthdays)):
            matches += 1
    return matches / trials


def exact_birthday_probability(group_size: int) -> float:
    """Computes exact combinatorial probability of at least one shared birthday."""
    if group_size > 365:
        return 1.0
    prob_unique = 1.0
    for i in range(group_size):
        prob_unique *= (365 - i) / 365
    return 1.0 - prob_unique


def estimate_pi(num_darts: int = 200_000) -> float:
    """Estimates Pi using uniform random points inside a [-1, 1] x [-1, 1] square."""
    inside_circle = 0
    for _ in range(num_darts):
        x = random.uniform(-1.0, 1.0)
        y = random.uniform(-1.0, 1.0)
        if x * x + y * y <= 1.0:
            inside_circle += 1
    return 4.0 * inside_circle / num_darts


def simulate_monty_hall(trials: int = 20_000) -> tuple[float, float]:
    """Compares win rates of staying vs. switching doors in the Monty Hall problem."""
    stay_wins = 0
    switch_wins = 0

    for _ in range(trials):
        prize_door = random.randint(0, 2)
        player_choice = random.randint(0, 2)

        # Host opens a door that is neither the prize nor the player's initial choice
        available_to_open = [
            door for door in range(3) if door != prize_door and door != player_choice
        ]
        opened_door = random.choice(available_to_open)

        # The remaining unopened door if the player switches
        switched_choice = next(
            door for door in range(3) if door != player_choice and door != opened_door
        )

        if player_choice == prize_door:
            stay_wins += 1
        if switched_choice == prize_door:
            switch_wins += 1

    return stay_wins / trials, switch_wins / trials


def run_simulations(group_size: int, num_darts: int, trials: int) -> None:
    if group_size < 1 or num_darts < 1 or trials < 1:
        raise ValueError("Group size, darts, and trials must all be positive integers.")

    sim_bday = simulate_birthday_paradox(group_size, trials)
    exact_bday = exact_birthday_probability(group_size)
    pi_est = estimate_pi(num_darts)
    stay_rate, switch_rate = simulate_monty_hall(trials)

    print("\n" + "=" * 56)
    print(f"1. Birthday Paradox (Group Size = {group_size}, Trials = {trials:,})")
    print(f"   Simulated Probability : {sim_bday:.4%}")
    print(f"   Exact Math Probability: {exact_bday:.4%}")
    print(f"   Absolute Difference   : {abs(sim_bday - exact_bday):.4%}")
    print("-" * 56)
    print(f"2. Monte Carlo Pi Estimation ({num_darts:,} random darts)")
    print(f"   Estimated Pi          : {pi_est:.6f}")
    print(f"   Actual Pi             : {math.pi:.6f}")
    print(f"   Approximation Error   : {abs(math.pi - pi_est):.6f}")
    print("-" * 56)
    print(f"3. Monty Hall Problem ({trials:,} game trials)")
    print(f"   Stay Strategy Win %   : {stay_rate:.4%} (Theory: 33.3333%)")
    print(f"   Switch Strategy Win % : {switch_rate:.4%} (Theory: 66.6667%)")
    print("=" * 56)


def main() -> None:
    print("=== Monte Carlo Probability Simulator ===")
    print("Press Enter on any prompt to use the default values.\n")

    try:
        group_input = input("Group size for Birthday Paradox [default 23]: ").strip()
        group_size = int(group_input) if group_input else 23

        darts_input = input("Random darts for Pi estimation [default 200000]: ").strip()
        num_darts = int(darts_input) if darts_input else 200_000

        trials_input = input("Trials for Birthday & Monty Hall [default 20000]: ").strip()
        trials = int(trials_input) if trials_input else 20_000

        run_simulations(group_size, num_darts, trials)
    except Exception as err:
        print(f"\nInvalid numeric input: {err}")


if __name__ == "__main__":
    main()
