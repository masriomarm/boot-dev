SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]

RANKS = ["2", "3", "4", "5", "6", "7", "8",
         "9", "10", "Jack", "Queen", "King", "Ace"]


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.rank_index = SUITS.index(suit)
        self.suit_index = RANKS.index(rank)

    def __eq__(self, other):
        rank = self.rank_index == other.rank_index
        suit = self.suit_index == other.suit_index
        print(self, other)
        return (rank and suit)

    def __lt__(self, other):
        rank = other.rank_index
        suit = other.suit_index
        print(self, other)
        if self.rank_index == rank:
            if self.suit_index < suit:
                return True
        else:
            if self.rank_index < rank:
                return True

        return False

    def __gt__(self, other):
        rank = other.rank_index
        suit = other.suit_index
        print(self, other)
        if self.rank_index == rank:
            if self.suit_index > suit:
                return True
        else:
            if self.rank_index > rank:
                return True

        return False

    # don't touch below this line

    def __str__(self):
        return f"{self.rank} of {self.suit}"
