import random
from games.helpers import ask_for_bet
from rich.console import Console
from rich.panel import Panel

console = Console()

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
    hand_text = ' | '.join(visible_cards)
    console.print(
        Panel.fit(hand_text, title=label)
    )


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
            console.print('[red]U heeft geen saldo meer. Het spel wordt beëindigd.[/red]')
            return balance
        intro_text = f'\n[purple]Win jij van de dealer?[/purple]\nHuidige Saldo: €{balance:.2f}\n'
        console.print(
            Panel.fit(intro_text, title="Casino de Gouden Driehoek - Blackjack")
        )
        continue_playing = input('Druk op Enter om te spelen of typ "stop" om terug te gaan: ').strip().lower()
        if continue_playing == 'stop':
            return balance
        elif continue_playing != '':
            console.print('[red]Ongeldige invoer. Druk op Enter of typ "stop".[/red]')
            continue
        bet_amount = ask_for_bet(balance)
        balance -= bet_amount

        deck = create_deck()
        player_hand = []
        dealer_hand = []

        for _ in range(2):
            draw_card(deck, player_hand)
            draw_card(deck, dealer_hand)

        show_hand("Uw hand", player_hand)
        show_hand("Dealer hand", dealer_hand, hide_card=True)
        console.print(f'Uw totaal: [b]{calculate_hand_value(player_hand)}[/b]')
        while calculate_hand_value(player_hand) < 21:
            choice = input('Hit of Stand: ').strip().lower()
            if choice == 'stand':
                break
            elif choice == 'hit':
                card = draw_card(deck, player_hand)
                console.print(f'U trekt: [cyan]{card}[/cyan]')
                show_hand("Uw hand", player_hand)
                console.print(f'Uw totaal: [b]{calculate_hand_value(player_hand)}[/b]')
            else:
                console.print('[red]Ongeldige invoer. Typ Hit of Stand[/red]')
                continue

        if calculate_hand_value(player_hand) > 21:

            balance_color = "red"
            result_message = "BUST. U heeft verloren"

            bust_text = (f'Uw eindtotaal: [b]{calculate_hand_value(player_hand)}[/b]'
                f'\n[{balance_color}]{result_message}[/{balance_color}]\n'
            )
            bust_text += f'Uw nieuwe saldo: [{balance_color}]€{balance:.2f}[/{balance_color}]'

            console.print(
                Panel.fit(
                    bust_text,
                    title="Casino de Gouden Driehoek - Blackjack resultaat"
                )
            )
            continue

        show_hand('Dealer hand', dealer_hand)
        while calculate_hand_value(dealer_hand) < 17:
            card = draw_card(deck, dealer_hand)
            console.print(f'\nDealer trekt: [cyan]{card}[/cyan]')
            show_hand("Dealer hand", dealer_hand)
            console.print(f'Dealer totaal: [b]{calculate_hand_value(dealer_hand)}[/b]')

        player_total = calculate_hand_value(player_hand)
        dealer_total = calculate_hand_value(dealer_hand)
        result_text = (
            f'Uw eindtotaal: [b]{player_total}[/b]\n'
            f'Dealer eindtotaal: [b]{dealer_total}[/b]\n'
        )

        if dealer_total > 21:
            result_message = 'Dealer is BUST. U heeft gewonnen!'
            balance_color ="green"
            balance += 2 * bet_amount
        elif player_total > dealer_total:
            result_message = 'U heeft meer dan de dealer. Gefeliciteerd!'
            balance_color = "green"
            balance += 1.5 * bet_amount
        elif player_total == dealer_total:
            balance += bet_amount
            balance_color = "yellow"
            result_message = 'PUSH. U heeft evenveel als de dealer. inzet terug'
        else:
            balance_color = "red"
            result_message = "De dealer heeft gewonnen."

        result_text += f'\n[{balance_color}]{result_message}[/{balance_color}]\n'
        result_text += f'Uw nieuwe saldo: [{balance_color}]€{balance:.2f}[/{balance_color}]'

        console.print(
            Panel.fit(
                result_text,
                title="Casino de Gouden Driehoek - Blackjack resultaat"
            )
        )


