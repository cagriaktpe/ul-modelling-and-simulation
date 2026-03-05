import random

def get_counter_value_to_return_initial(flea_count_dog1, flea_count_dog2, total_fleas):
    counter = 0

    while True:
        random_number = random.randint(1, 1000)

        if random_number <= int(1000 * flea_count_dog1 / total_fleas):
            flea_count_dog1 -= 1
            flea_count_dog2 += 1
        else:
            flea_count_dog1 += 1
            flea_count_dog2 -= 1
        counter += 1

        if flea_count_dog1 == total_fleas:
            print("Returning to (n, 0) state count: ", counter)
            return counter

def main():
    total_fleas = int(input("Total flea count: "))
    initial_flea_dog1 = int(input(f"Dog 1 flea count (0-{total_fleas}): "))
    flea_count_dog1 = initial_flea_dog1
    flea_count_dog2 = total_fleas - initial_flea_dog1

    if total_fleas > 23:
        print("Warning: High total flea count may lead to long computation times. Please wait.")

    # first part
    for i in range(1, total_fleas + 1):
        random_number = random.randint(1, 1000)
        dog1_ratio = int(1000 * flea_count_dog1 / total_fleas)
        if i == 1:
            flea_count_dog1 -= 1
            flea_count_dog2 += 1
        else:
            if random_number <= dog1_ratio:
                flea_count_dog1 -= 1
                flea_count_dog2 += 1
            else:
                flea_count_dog1 += 1
                flea_count_dog2 -= 1

        print(f"Random number: {random_number}")
        print(f"i: {i} ({flea_count_dog1},{flea_count_dog2})")

    print("\n")

    # second part
    trialCount = int(input("Number of trials to run (second part): "))
    print("\n")
    count = 0
    print("Starting trials for: (%d, %d)" % (total_fleas, 0))
    for _ in range(trialCount):
        count += get_counter_value_to_return_initial(total_fleas, 0, total_fleas)
        print(f"Trial {_ + 1} complete.")
    print("Average count for second part: ", count / trialCount)


if __name__ == "__main__":
    main()