import random
from typing import List, Tuple, Dict
import statistics
from Player import Player

PAYOFF = {
    ('C', 'C'): (4, 4),
    ('C', 'D'): (0, 5),
    ('D', 'C'): (5, 0),
    ('D', 'D'): (2, 2),
}

MAPPING = {
    'Cooperator': 'C', 'Defector': 'D', 'Random': 'R', 'TFT': 'TFT', 'GT': 'GT',
    'C': 'C', 'D': 'D', 'R': 'R'
}

ROUNDS_PER_CONTEST = 10

def play_contest(p1: Player, p2: Player, rounds: int = ROUNDS_PER_CONTEST) -> Tuple[int, int]:
    p1.reset(); p2.reset()

    score1 = 0
    score2 = 0

    for _ in range(rounds):
        m1 = p1.move()
        m2 = p2.move()
        pts1, pts2 = PAYOFF[(m1, m2)]
        score1 += pts1
        score2 += pts2
        p1.record(m1, m2)
        p2.record(m2, m1)

    return score1, score2

def make_players(counts: Dict[str, int], rng_seed: int = None) -> List[Player]:
    rng = random.Random(rng_seed)
    players: List[Player] = []

    mapping = {
        'Cooperator': 'C', 'Defector': 'D', 'Random': 'R', 'TFT': 'TFT', 'GT': 'GT',
        'C': 'C', 'D': 'D', 'R': 'R'
    }

    for k, v in counts.items():
        key = mapping.get(k, k)
        for _ in range(v):
            p = Player(key, random.Random(rng.random()))
            players.append(p)

    return players

def run_tournament(players: List[Player]) -> Dict[int, Tuple[str, int]]:
    n = len(players)
    scores = [0] * n

    for i in range(n):
        for j in range(i + 1, n):
            # Isolate rngs with creating new Player instances for each contest
            p_i = Player(players[i].strategy, random.Random(random.random()))
            p_j = Player(players[j].strategy, random.Random(random.random()))

            s_i, s_j = play_contest(p_i, p_j)

            scores[i] += s_i
            scores[j] += s_j

    result = {i: (players[i].strategy, scores[i]) for i in range(n)}
    return result


def summarize_by_strategy(results: Dict[int, Tuple[str, int]]) -> Dict[str, Dict[str, float]]:
    groups: Dict[str, List[int]] = {}

    for _, (strat, score) in results.items():
        groups.setdefault(strat, []).append(score)

    summary = {}

    for strat, scores in groups.items():
        summary[strat] = {
            'count': len(scores),
            'avg_score': statistics.mean(scores) if scores else 0.0,
            'total_scores': sum(scores)
        }

    return summary

def find_best_from_averages(averages: Dict[str, float]) -> List[str]:
    max_value = max(averages.values())
    return [key for key, value in averages.items() if value == max_value]


def simulate_and_print_field(counts: Dict[str, int], trials: int = 50):
    print("Field counts:", counts)

    accumulator: Dict[str, List[float]] = {}

    for t in range(trials):
        players = make_players(counts, rng_seed=t + 1)
        tournament_results = run_tournament(players)
        summ = summarize_by_strategy(tournament_results)

        for strat, data in summ.items():
            accumulator.setdefault(strat, []).append(data['avg_score'])

    print(f"Averaged over {trials} tournaments:")

    for strat, vals in accumulator.items():
        print(f"  {strat}: Average final score = {statistics.mean(vals):.2f}, (n={len(vals)})")

    print()

    return {strat: statistics.mean(vals) for strat, vals in accumulator.items()}

def find_example_where_cooperator_beats_defector(total_players: int = 30, trials: int = 1000) -> Dict[str, int]:
    rng = random.Random(42)
    for attempt in range(2000):
        # generate random composition of the other (total_players-1) players
        remaining = total_players - 1
        # sample non-negative integers for 4 strategies
        c = rng.randint(0, remaining)
        remaining1 = remaining - c
        d = rng.randint(0, remaining1)
        remaining2 = remaining1 - d
        r = rng.randint(0, remaining2)
        remaining3 = remaining2 - r
        tft = remaining3
        field = {'C': c, 'D': d, 'R': r, 'TFT': tft}
        avgs = simulate_and_print_field(field, trials=trials)

        if avgs.get('C', 0) > avgs.get('D', 0):
            scenario = field.copy()
            scenario['C'] += 1  # add our Cooperator
            return scenario
        
    return {}

def first_part():
    print("Enter number of players for each strategy...")

    c = int(input("Enter number of Cooperators: "))
    d = int(input("Enter number of Defectors: "))
    r = int(input("Enter number of Random players: "))
    tft = int(input("Enter number of TFT players: "))

    trial_count = int(input("Enter number of tournament trials to simulate: "))

    counts = {'C': c, 'D': d, 'R': r, 'TFT': tft}

    simulate_and_print_field(counts, trials=trial_count)

def question1a():
    print("--- Scenario 1a: 5 Cooperator, 5 Defector, 19 Random ---")

    for strategy in ['C', 'D', 'R', 'TFT']:
        field_a = {'C': 5, 'D': 5, 'R': 19, 'TFT': 0}
        print(f"Testing choice: {strategy}")
        print()
        field_a[strategy] += 1
        averages_a = simulate_and_print_field(field_a, trials=100)
        best_choice_a = find_best_from_averages(averages_a)
        print(f"Best choice in Scenario 1a: {best_choice_a}\n")
        print("--------------------------------------------------")

def question1b():
    print("--- Scenario 1b: 8 Cooperator, 7 Defector, 14 TFT ---")

    for strategy in ['C', 'D', 'R', 'TFT']:
        field_b = {'C': 8, 'D': 7, 'TFT': 14, 'R': 0}
        print(f"Testing choice: {strategy}")
        print()
        field_b[strategy] += 1
        averages_b = simulate_and_print_field(field_b, trials=100)
        best_choice_b = find_best_from_averages(averages_b)
        print(f"Best choice in Scenario 1b: {best_choice_b}\n")
        print("--------------------------------------------------")

def question2a():
    print("--- Question 2: best strategy when majority are Defectors ---")
    field_def_major = {'C': 0, 'D': 15, 'R': 0, 'TFT': 14}
    averages_def1 = simulate_and_print_field(field_def_major, trials=500)
    best_choice_def1 = find_best_from_averages(averages_def1)
    print("Best choice def major 1:", best_choice_def1)

    field_def_major2 = {'C': 14, 'D': 15, 'R': 0, 'TFT': 0}
    averages_def2 = simulate_and_print_field(field_def_major2, trials=500)
    best_choice_def2 = find_best_from_averages(averages_def2)
    print("Best choice def major 2:", best_choice_def2)

    field_def_major3 = {'C': 0, 'D': 15, 'R': 14, 'TFT': 0}
    averages_def3 = simulate_and_print_field(field_def_major3, trials=500)
    best_choice_def3 = find_best_from_averages(averages_def3)
    print("Best choice def major 3:", best_choice_def3)

    field_def_major4 = {'C': 0, 'D': 20, 'R': 10, 'TFT': 0}
    averages_def4 = simulate_and_print_field(field_def_major4, trials=500)
    best_choice_def4 = find_best_from_averages(averages_def4)
    print("Best choice def major 4:", best_choice_def4)
    print("--------------------------------------------------")

    field_def_major5 = {'C': 0, 'D': 24, 'R': 0, 'TFT': 6}
    averages_def5 = simulate_and_print_field(field_def_major5, trials=500)
    best_choice_def5 = find_best_from_averages(averages_def5)
    print("Best choice def major 5:", best_choice_def5)

    field_def_major6 = {'C': 0, 'D': 25, 'R': 0, 'TFT': 5}
    averages_def6 = simulate_and_print_field(field_def_major6, trials=500)
    best_choice_def6 = find_best_from_averages(averages_def6)
    print("Best choice def major 6:", best_choice_def6)

    field_def_major7 = {'C': 0, 'D': 26, 'R': 0, 'TFT': 4}
    averages_def7 = simulate_and_print_field(field_def_major7, trials=500)
    best_choice_def7 = find_best_from_averages(averages_def7)
    print("Best choice def major 7:", best_choice_def7)

def question2b():
    field_tft_major = {'C': 0, 'D': 14, 'R': 0, 'TFT': 15}
    print("--- Question 2: best strategy when majority are TFTs ---")
    averages_tft1 = simulate_and_print_field(field_tft_major, trials=500)
    best_choice_tft1 = find_best_from_averages(averages_tft1)
    print("Best choice tft major 1:", best_choice_tft1)

    field_tft_major2 = {'C': 14, 'D': 0, 'R': 0, 'TFT': 15}
    averages_tft2 = simulate_and_print_field(field_tft_major2, trials=500)
    best_choice_tft2 = find_best_from_averages(averages_tft2)
    print("Best choice tft major 2:", best_choice_tft2)

    field_tft_major3 = {'C': 0, 'D': 14, 'R': 0, 'TFT': 15}
    averages_tft3 = simulate_and_print_field(field_tft_major3, trials=500)
    best_choice_tft3 = find_best_from_averages(averages_tft3)
    print("Best choice tft major 3:", best_choice_tft3)

    field_tft_major4 = {'C': 0, 'D': 0, 'R': 14, 'TFT': 15}
    averages_tft4 = simulate_and_print_field(field_tft_major4, trials=500)
    best_choice_tft4 = find_best_from_averages(averages_tft4)
    print("Best choice tft major 4:", best_choice_tft4)
    print("--------------------------------------------------")

    field_tft_major5 = {'C': 0, 'D': 6, 'R': 0, 'TFT': 24}
    averages_tft5 = simulate_and_print_field(field_tft_major5, trials=500)
    best_choice_tft5 = find_best_from_averages(averages_tft5)
    print("Best choice tft major 5:", best_choice_tft5)

    field_tft_major6 = {'C': 0, 'D': 5, 'R': 0, 'TFT': 25}
    averages_tft6 = simulate_and_print_field(field_tft_major6, trials=500
    )
    best_choice_tft6 = find_best_from_averages(averages_tft6)
    print("Best choice tft major 6:", best_choice_tft6)

    field_tft_major7 = {'C': 0, 'D': 4, 'R': 0, 'TFT': 26}
    averages_tft7 = simulate_and_print_field(field_tft_major7, trials=500
    )
    best_choice_tft7 = find_best_from_averages(averages_tft7)
    print("Best choice tft major 7:", best_choice_tft7)

    field_tft_major8 = {'C': 0, 'D': 13, 'R': 0, 'TFT': 15}
    averages_tft8 = simulate_and_print_field(field_tft_major8, trials=500)
    best_choice_tft8 = find_best_from_averages(averages_tft8)
    print("Best choice tft major 8:", best_choice_tft8)

    print("--------------------------------------------------")
    field_tft_major9 = {'C': 14, 'D': 1, 'R': 0, 'TFT': 15}
    averages_tft9 = simulate_and_print_field(field_tft_major9, trials=500)
    best_choice_tft9 = find_best_from_averages(averages_tft9)
    print("Best choice tft major 9:", best_choice_tft9)

    field_tft_major10 = {'C': 14, 'D': 0, 'R': 1, 'TFT': 15}
    averages_tft10 = simulate_and_print_field(field_tft_major10, trials=500)
    best_choice_tft10 = find_best_from_averages(averages_tft10)
    print("Best choice tft major 10:", best_choice_tft10)

    print("--------------------------------------------------")
    field_tft_major11 = {'C': 1, 'D': 14, 'R': 0, 'TFT': 15}
    averages_tft11 = simulate_and_print_field(field_tft_major11, trials=500)
    best_choice_tft11 = find_best_from_averages(averages_tft11)
    print("Best choice tft major 11:", best_choice_tft11)

    field_tft_major12 = {'C': 0, 'D': 14, 'R': 1, 'TFT': 15}
    averages_tft12 = simulate_and_print_field(field_tft_major12, trials=500)
    best_choice_tft12 = find_best_from_averages(averages_tft12)
    print("Best choice tft major 12:", best_choice_tft12)

    print("--------------------------------------------------")
    field_tft_major13 = {'C': 1, 'D': 0, 'R': 14, 'TFT': 15}
    averages_tft13 = simulate_and_print_field(field_tft_major13, trials=500)
    best_choice_tft13 = find_best_from_averages(averages_tft13)
    print("Best choice tft major 13:", best_choice_tft13)

    field_tft_major14 = {'C': 0, 'D': 1, 'R': 14, 'TFT': 15}
    averages_tft14 = simulate_and_print_field(field_tft_major14, trials=500)
    best_choice_tft14 = find_best_from_averages(averages_tft14)
    print("Best choice tft major 14:", best_choice_tft14)
    

def question3():
    # Question 3: best strategy while playing a contest with a Random player (pairwise contest)
    choices = ['C', 'D', 'R', 'TFT', 'GT']
    trials = 2000
    pair_results = {}
    print(f"--- Question 3: best strategy vs Random in a single contest (10 rounds) ---")
    print("Trial count per strategy:", trials)
    for choice in choices:
        totals = []
        for t in range(trials):
            p1 = Player(choice, random)
            p2 = Player('R', random)
            s1, s2 = play_contest(p1, p2)
            totals.append(s1)
        pair_results[choice] = statistics.mean(totals)
    for strat, val in pair_results.items():
        print(f"  {strat} vs Random: avg score = {val:.2f}")
    print(f"Best single-contest choice vs Random: {max(pair_results, key=pair_results.get)}\n")

def question4():
    print("--- Question 4: Finding scenario where Cooperators beat Defectors ---")
    scenario = find_example_where_cooperator_beats_defector(total_players=30, trials=1000)
    if scenario:
        print(f"Scenario found: {scenario}")
    else:
        print("No suitable scenario found.")    


if __name__ == '__main__':
    first_part()