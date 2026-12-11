"""
Project 160: Lottery & Raffle Draw Simulator
Concepts: random.sample, mathematical combinations, sets.
"""
import random
import math

def main():
    print("=== LOTTERY DRAW SIMULATOR (6/49) ===")
    print("In standard 6/49 lottery, 6 numbers are drawn from 1 to 49.")
    total_combinations = math.comb(49, 6)
    print(f"Odds of winning jackpot: 1 in {total_combinations:,}")

    user_nums = set()
    print("\nEnter your 6 lucky numbers (1 to 49):")
    while len(user_nums) < 6:
        n = int(input(f"Number #{len(user_nums) + 1}: "))
        if 1 <= n <= 49 and n not in user_nums:
            user_nums.add(n)
        else:
            print("Number must be unique and between 1 and 49.")

    winning_nums = set(random.sample(range(1, 50), 6))

    matches = user_nums.intersection(winning_nums)
    print(f"\nYour Ticket:     {sorted(user_nums)}")
    print(f"Winning Numbers: {sorted(winning_nums)}")
    print(f"Matches:         {len(matches)} -> {sorted(matches)}")

    if len(matches) == 6: print("[SUCCESS] JACKPOT WINNER!")
    elif len(matches) >= 3: print("[PRIZE] Prize winner! Congratulations!")
    else: print("No prize this time. Better luck on the next draw!")

if __name__ == "__main__":
    main()
