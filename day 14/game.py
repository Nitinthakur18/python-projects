#Angela Yu's code
import random
import art
import data


def format_data(account):
    """Format account data into printable format."""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"


def check_answer(guess, a_followers, b_followers):
    """Checks followers against user's guess."""
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"


def game():
    score = 0
    game_should_continue = True
    account_b = random.choice(data.items)

    while game_should_continue:

        account_a = account_b
        account_b = random.choice(data.items)

        while account_a == account_b:
            account_b = random.choice(data.items)

        print(f"Compare A: {format_data(account_a)}")
        print(art.vs)
        print(f"Against B: {format_data(account_b)}")

        guess = input("Who has more followers? Type 'A' or 'B': ").lower()

        a_followers = account_a["follower_count"]
        b_followers = account_b["follower_count"]

        is_correct = check_answer(guess, a_followers, b_followers)

        print("\n" * 20)
        print(art.logo)

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}")


game()