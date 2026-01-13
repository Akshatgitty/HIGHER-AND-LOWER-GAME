#import logo
from art import logo ,vs
from data_game import data
import random 




def check_answer(user_guess,a_followers,b_followers):
    if a_followers > b_followers:
       return user_guess=="a"
    else:
        return user_guess=="b"
print(logo)
score=0
game_should_continue=True
print("/n" * 20)
print(logo)

account_b=random.choice(data)

#genrating printable data
while game_should_continue:
            

            account_a=account_b
            account_b=random.choice(data)
            #generate the random account 
            if account_a==account_b:
                account_b=random.choice(data)

            
            def  format_data(account):
                #genrating printable data 
                account_name=account["name"]
                account_desc=account["description"]
                account_country=account["country"]
                return (f"{account_name}, a {account_desc} from {account_country}")


            print(f"COMPARE A:{format_data(account_a)}")
            print(vs)
            print(f"COMPARE B:{format_data(account_b)}")
            





            # taking  the guess 
            guess = input("WHO HAS MORE FOLLOWERS ON INSTAGRAM: A OR B ? ").lower()


            # taking count of followers from the list
            a_follower_count = account_a["follower_count"]
            b_follower_count = account_b["follower_count"]


            # checking the user 
            is_correct=check_answer( guess,a_follower_count ,b_follower_count)
            if is_correct:
                score+=1
                print(f"you are right .CURRENT SCORE:{score}")
            else:
                print(f"SORRY THATS WRONG . FINAL SCORE:{score}")
                game_should_continue=False

