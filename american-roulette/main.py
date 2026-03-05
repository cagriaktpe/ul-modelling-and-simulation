import random

def play_roulette_round(bet_color):
    # 0-17: red, 18-35: black, 36: 0, 37: 00
    outcome = random.randint(0, 37)
    if bet_color == 'red' and 0 <= outcome <= 17:
        return True
    elif bet_color == 'black' and 18 <= outcome <= 35:
        return True
    return False

# if win player gains $1, else loses $1
def simulate_strategy_S1(starting_money, goal_money, bet_color):
    money = starting_money
    while 0 < money < goal_money:
        win = play_roulette_round(bet_color)
        if win:
            money += 1
        else:
            money -= 1
    return money >= goal_money  # True if player reached the goal, else False

# if lose double the bet next round, if win reset to $1
def simulate_martingale(starting_money, goal_money, bet_color):
    money = starting_money
    bet_amount = 1
    while 0 < money < goal_money:
        win = play_roulette_round(bet_color)
        if win:
            money += bet_amount
            bet_amount = 1
        else:
            money -= bet_amount
            bet_amount *= 2
            # all in
            if bet_amount > money:
                bet_amount = money
    return money >= goal_money

def estimate_success_probability(starting_money, goal_increment, bet_color, trial_count, strategy):

    if strategy == 'S1':
        successes = sum(
            simulate_strategy_S1(starting_money, starting_money + goal_increment, bet_color)
            for _ in range(trial_count)
        )
    else:  
        successes = sum(
            simulate_martingale(starting_money, starting_money + goal_increment, bet_color)
            for _ in range(trial_count)
    
        )
    print(f"Total successes: {successes} out of {trial_count}")
    return successes / trial_count

def theoretical_probability(starting_money, goal_increment):
    q = 18 / 38  # Probability of winning on red or black
    w = (1 - q) / q
    numerator = w ** starting_money - 1
    denominator = w ** (starting_money + goal_increment) - 1
    return numerator / denominator

if __name__ == "__main__":
    starting_money = int(input("Enter starting money (n): "))
    goal_increment = int(input("Enter goal earning increment (m): "))
    trial_count = int(input("Enter number of trials: "))

    while True:
        bet_color = input("Enter bet color (red/black): ").strip().lower()
        if bet_color in ['red', 'black']:
            break
        print("Invalid color! Please enter 'red' or 'black'.")

    while True:
        strategy = input("Choose strategy S1 or Martingale (M): ").strip().upper()
        if strategy in ['S1', 'M']:
            break
        print("Invalid strategy! Please enter 'S1' or 'M'.")

    probability = estimate_success_probability(
        starting_money, goal_increment, bet_color, trial_count, strategy
    )

    print(f"Estimated probability of reaching goal: {probability:.8f}")
    theo_prob = theoretical_probability(starting_money, goal_increment)
    print(f"Theoretical probability of reaching goal: {theo_prob:.8f}")