import random

computer_number = random.randint(1, 100)
tries = 0

while True:
    player_input = input('Guess the number (1-100): ')
    if not player_input.isdigit():
        print('Invalid input. Please try again')
        tries += 1
        continue

    player_number = int(player_input)

    if player_number == computer_number:
        print('Congratulations, you guessed the number!')
        tries += 1
        break
    elif player_number > computer_number:
        print('Too High!')
        tries += 1
    else:
        print('Too Low!')
        tries += 1

print(f'Total tries: {tries}')