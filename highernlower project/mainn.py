#import logo
from art import logo ,vs
print(logo)
from data_game import data
import random
score = 0
game_over = False

account_b = random.choice(data)

while not game_over:
    account_a = account_b
    account_b = random.choice(data)

    while account_a == account_b:
        account_b = random.choice(data)

    print(f"COMPARE A: {format_data(account_a)}")
    print(vs)
    print(f"COMPARE B: {format_data(account_b)}")

    guess = input("WHO HAS MORE FOLLOWERS ON INSTAGRAM: A OR B ? ").strip().lower()

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    if is_correct:
        score += 1
        print(f"✅ You are right! CURRENT SCORE: {score}")
    else:
        game_over = True
        print(f"❌ Sorry, that's wrong. FINAL SCORE: {score}")
