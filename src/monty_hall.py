import random
def monty_hall_game(switch_doors) -> bool:
    doors = ["Car"] + ["Goat"] * 2
    
    random.shuffle(doors)
    initial_choice = random.choice(range(3))
    
    if switch_doors:
        doors_revealed = [i for i in range(3) if i != initial_choice and doors[i]=='Goat']
        door_revealed = random.choice(doors_revealed)
        final_choice = [i for i in range(3) if i != initial_choice and i != door_revealed][0]
    else:
        final_choice = initial_choice
    return doors[final_choice] == 'Car'


def simulate_game(num_game):
    num_wins_without_switching = sum([monty_hall_game(False) for _ in range(num_game)])
    num_wins_with_switching = sum([monty_hall_game(True) for _ in range(num_game)])
    return num_wins_with_switching, num_wins_without_switching 


if __name__ == "__main__":
    num_games = 1000
    win_percent_with_switching, win_percent_without_switching = simulate_game(num_games)


