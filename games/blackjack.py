import random
from games.helpers import ask_for_bet

DIVIDER = '-'
SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]


def create_deck():
    deck = [suit + rank for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck


def draw_card(deck, hand):
    card = deck.pop()
    hand.append(card)
    return card


def show_hand(label, hand, hide_card=False):
    if hide_card:
        visible_cards = hand[:1] + ['??']
    else:
        visible_cards = hand
    print(f"{label}: {' | '.join(visible_cards)}")


def calculate_card_value(card):
    rank = card[1:]
    if rank in ('10', 'K', 'Q', 'J'):
        value = 10
    elif rank == 'A':
        value = 11
    else:
        value = int(rank)

    return value


def calculate_hand_value(hand):
    total = 0
    number_of_aces = 0

    for card in hand:
        total += calculate_card_value(card)
        if card[1:] == 'A':
            number_of_aces += 1
    while total > 21 and number_of_aces > 0:
        total -= 10
        number_of_aces -= 1
    return total


def play_blackjack(balance):
    while True:
        if balance <= 0:
            print('U heeft geen saldo meer. Het spel wordt beëindigd.')
            return balance
        print(
            'Casino de Gouden Driehoek - Blackjack\n'
            f'{DIVIDER * 37}\n'
            f'\nHuidige Saldo: €{balance:.2f}\n'
        )
        continue_playing = input('Druk op Enter om te spelen of typ "stop" om terug te gaan: ').strip().lower()
        if continue_playing == 'stop':
            return balance
        elif continue_playing != '':
            print('Ongeldige invoer. Druk op Enter of typ "stop".')
            continue
        bet_amount = ask_for_bet(balance)
        balance -= bet_amount

        deck = create_deck()
        player_hand = []
        dealer_hand = []

        for _ in range(2):
            draw_card(deck, player_hand)
            draw_card(deck, dealer_hand)
        print()
        show_hand("Uw hand", player_hand)
        show_hand("Dealer hand", dealer_hand, hide_card=True)
        print(f'Uw totaal: {calculate_hand_value(player_hand)}')
        while calculate_hand_value(player_hand) < 21:
            choice = input('Hit of Stand: ').strip().lower()
            if choice == 'stand':
                break
            elif choice == 'hit':
                card = draw_card(deck, player_hand)
                print(f'U trekt: {card}')
                show_hand("Uw hand", player_hand)
                print(f'Uw totaal: {calculate_hand_value(player_hand)}')
            else:
                print('Ongeldige invoer. Typ Hit of Stand')
                continue

        if calculate_hand_value(player_hand) > 21:
            print('BUST. U heeft verloren\n')
            print(f'Uw nieuwe saldo: €{balance:.2f}\n')
            continue
        show_hand('Dealer hand', dealer_hand)
        while calculate_hand_value(dealer_hand) < 17:
            card = draw_card(deck, dealer_hand)
            print(f'\nDealer trekt: {card}')
            show_hand("Dealer hand", dealer_hand)
            print(f'Dealer totaal: {calculate_hand_value(dealer_hand)}')

        player_total = calculate_hand_value(player_hand)
        dealer_total = calculate_hand_value(dealer_hand)
        print(f'\nUw eindtotaal: {player_total}')
        print(f'Dealer eindtotaal: {dealer_total}\n')
        if dealer_total > 21:
            print('Dealer is BUST. U heeft gewonnen!')
            balance += 2 * bet_amount
        elif player_total > dealer_total:
            print('U heeft meer dan de dealer. Gefeliciteerd!')
            balance += 1.5 * bet_amount
        elif player_total == dealer_total:
            balance += bet_amount
            print('PUSH. U heeft evenveel als de dealer. inzet terug')
        else:
            print("De dealer heeft gewonnen.")

        print(f'Uw nieuwe saldo: €{balance:.2f}\n')


