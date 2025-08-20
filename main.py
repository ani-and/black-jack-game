import random

from art import logo

user_cards = []
comp_cards = []

user_total = 0
comp_total = 0

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    chosen_card = random.choice(cards)
    return chosen_card

def user_deal_add():
    global user_total
    user_deal = deal_card()
    user_cards.append(user_deal)
    user_total += user_deal

def comp_deal_add():
    global comp_total
    comp_deal = deal_card()
    comp_cards.append(comp_deal)
    comp_total += comp_deal

def compare():
    if user_total == 21:
        print(f"You hit 21 cards! Blackjack!!! The computer had {comp_total}")
    elif user_total == 21:
        print(f"The computer hit 21 cards! Blackjack!!! You had {user_total}")
    elif user_total > 21:
        print(f"The computer had a total of {comp_total}...You went over 21 cards and had {user_total}")
    elif comp_total > 21:
        print(f"The computer went over 21 cards and had a total of {comp_total} and you had {user_total}")
    elif comp_total > user_total:
        print(f"You lost..The computer had a total of {comp_total} and you had a total of {user_total}")
    elif user_total > comp_total:
        print(f"You Won!!! The computer had a total of {comp_total} and you had a total of {user_total}")
    elif user_total == comp_total:
        print(f"You Drew! The computer had a total of {comp_total} and you had a total of {user_total}")


def play_game():
    # Deal the cards
    for dealt_card in range(2):
        comp_deal_add()
        user_deal_add()
    print(f"User cards are:{user_cards}\n")
    print(f"User total is {user_total}\n")
    print(f"1st Comp card is: {comp_cards[1]}\n")
    #Hit or Stand step
    is_game_on = True
    while is_game_on:
        drawing = input("If you want to draw more cards type y and if not type n.(If you go over 21 you lose)?: ").lower()
        if drawing == "y":
            user_deal_add()
            if comp_total <= 16:
                comp_deal_add()
            if 11 in comp_cards and comp_total >= 11:
                11 == 1
            if 11 in user_cards and user_total >= 11:
                11 == 1
            print(f"User cards are:{user_cards}\n")
            print(f"User total is {user_total}\n")
            if user_total >= 21 or comp_total >= 21:
                is_game_on = False
                compare()
        else:
            print(f"User cards are:{user_cards}\n")
            print(f"User total is {user_total}\n")
            print(f"Comp cards are: {comp_cards}\n")
            print(f"Comp total is {comp_total}\n")
            compare()
            is_game_on = False

playing = True
while playing:
    user_cards = []
    comp_cards = []
    user_total = 0
    comp_total = 0
    print("^" * 10)
    black = (input("Hello, do you want to play Blackjack? \n Type n for no and y for yes: ")).lower()
    if black == "y":
        print(logo)
        play_game()
    else:
        print("Thanks for playing")
        playing = False
