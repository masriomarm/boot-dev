import random


class DeckOfCards:
    SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
    RANKS = [
        "Ace",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "Jack",
        "Queen",
        "King",
    ]

    def __init__(self):
        cards = []
        cards = self.create_deck()
        self.__cards = cards

    def create_deck(self):
        cards = []
        for suit in self.SUITS:
            for rank in self.RANKS:
                cards.append((rank, suit))
        return cards

    def shuffle_deck(self):
        random.shuffle(self.__cards)

    def deal_card(self):
        ret = None
        if len(self.__cards):
            ret = self.__cards.pop()
        return ret
    # don't touch below this line

    def __str__(self):
        return f"The deck has {len(self.__cards)} cards"
