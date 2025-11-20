import game as game
from game import Deck, Hand, SUITS, RANKS
import tkinter as tk
from PIL import Image, ImageTk

PNG_FILE_NAMES = [
    # Clubs
    "2_of_clubs", "3_of_clubs", "4_of_clubs", "5_of_clubs", "6_of_clubs",
    "7_of_clubs", "8_of_clubs", "9_of_clubs", "10_of_clubs",
    "jack_of_clubs", "queen_of_clubs", "king_of_clubs", "ace_of_clubs",

    # Diamonds
    "2_of_diamonds", "3_of_diamonds", "4_of_diamonds", "5_of_diamonds", "6_of_diamonds",
    "7_of_diamonds", "8_of_diamonds", "9_of_diamonds", "10_of_diamonds",
    "jack_of_diamonds", "queen_of_diamonds", "king_of_diamonds", "ace_of_diamonds",

    # Hearts
    "2_of_hearts", "3_of_hearts", "4_of_hearts", "5_of_hearts", "6_of_hearts",
    "7_of_hearts", "8_of_hearts", "9_of_hearts", "10_of_hearts",
    "jack_of_hearts", "queen_of_hearts", "king_of_hearts", "ace_of_hearts",

    # Spades
    "2_of_spades", "3_of_spades", "4_of_spades", "5_of_spades", "6_of_spades",
    "7_of_spades", "8_of_spades", "9_of_spades", "10_of_spades",
    "jack_of_spades", "queen_of_spades", "king_of_spades", "ace_of_spades"
]

class Blackjack:
    def __init__(self):
        self.deck = Deck()
        self.player = Hand()
        self.dealer = Hand()
    
    def newgame(self):
        print("NEW HAND:")
        self.deck.check_size() #checks if enough cards are in deck, otherwise reshuffles all cards into deck
        self.player.clear_hand() #clears hand
        self.dealer.clear_hand() #clears hand
        
        #Initilizes the game
        for i in range(0,2):
            card = self.deck.deal()
            self.player.add_card(card)
            card = self.deck.deal()
            self.dealer.add_card(card)
             
    def playerhit(self):
        card = self.deck.deal()
        self.player.add_card(card)
        
    def player_card_file(self, index):
       file_path = self.player.cards[index].findimage()
       return file_path
    def dealer_card_file(self, index):
       file_path = self.dealer.cards[index].findimage()
       return file_path
    
    
        
        