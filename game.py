#This file will have all the classes for the game
import random
#Has lists and dictionaries for suits, ranks, and values of the card
SUITS = ('hearts', 'diamonds', 'clubs', 'spades')
RANKS = ('2', '3', '4', '5', '6', '7', '8', '9', '10', 'jack', 'queen', 'king', 'ace')
VALUES = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'jack': 10, 'queen': 10, 'king': 10, 'ace': 11}


#creates a card class
class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
    
    def getrank(self): # gets the rank of card
        return self.rank
    
    def value(self): # gets card value
        return VALUES[self.rank]
    
    def findimage(self): # For finding png file of card
        return f"{self.rank}_of_{self.suit}"

    def __str__(self): #For Terminal
        return f"{self.rank} of {self.suit}"

DECK = [Card(suit, rank) for suit in SUITS for rank in RANKS]    #Generates a deck of cards(52 cards are created in this deck) 

#creates a deck of cards
class Deck:
    def __init__(self):
        self.cards = DECK.copy()
        random.shuffle(self.cards)


    def deal(self):
        card = self.cards.pop()
        print(f"{card} was removed")
        return card
    
    def newdeck(self):
        self.cards = DECK.copy()
        random.shuffle(self.cards)
        print("Reshuffled Deck")
    
    def check_size(self):
        if len(self.cards) < 26:
            self.newdeck()  

class Hand:
    def __init__(self):
        self.cards = [] #holds cards in hand
        self.value = 0 # Hold hand value
        self.aces = 0  # To keep track of aces
        
    def gethandsize(self):
        return len(self.cards)
    
    def check_21(self):
        if self.value == 21:
            return True
        else:
            return False
    
    def getvalue(self):
        return self.value
    
    def add_card(self, card):
        self.cards.append(card)
        self.value += card.value()
        
        if card.getrank() == 'ace':
            self.aces += 1
        
        if self.value > 21 and self.aces > 0:
            self.value -= 10
            self.aces -= 1
    
    def clear_hand(self):
        self.cards.clear()
        self.value, self.aces = 0,0
                
    
        