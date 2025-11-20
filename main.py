import tkinter as tk
import Game_init
from Game_init import Blackjack
from Game_init import PNG_FILE_NAMES
from PIL import Image, ImageTk
#Default setting
WIDTH = 7
LENGTH = 2
PADX = 0
PADY = 0
# Create the main window
root = tk.Tk()
root.title("Simple Blackjack")

# Get screen width and height
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Set window dimensions
window_width = 1280
window_height = 720

# Calculate x and y coordinates for centering
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

# Set the window's geometry
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.grid_anchor('center')

#Init all strings on window
p_val = tk.IntVar(value = "")
d_val = tk.IntVar(value = "")
comment = tk.IntVar(value = '')
#init images on window
img_file = PNG_FILE_NAMES
dealer_index = 0
player_index = 0
player_photos = []
dealer_photos = []
INDEX = 2
#Init Game Class
bj = Blackjack()

#Disables Buttons
def disable_buttons():
    stand_button.config(state="disabled")
    hit_button.config(state="disabled")
#Enables Buttons    
def enable_buttons():
    stand_button.config(state="normal")
    hit_button.config(state="normal")
#checks if hand is 21
def check_21(hand):
    if hand.getvalue() == 21:
        return True
    else:
        return False
#Add card png to gameboard
def card_img(forplayer=False,fordealer=False,game_start=False,All = False):
    global dealer_index, player_index
    if forplayer or All:
        img = Image.open(f"Simple BlackJack/assest/{bj.player_card_file(player_index)}.png")
        img = img.resize((100, 200))
        photo = ImageTk.PhotoImage(img)
        player_photos.append(photo)
        tk.Label(root, image=photo).grid(row=4,column=player_index,padx=PADX,pady=PADY, sticky="nsew")
        player_index += 1
             
    if fordealer or All:
        img = Image.open(f"Simple BlackJack/assest/{bj.dealer_card_file(dealer_index)}.png")
        img = img.resize((100, 200))
        photo = ImageTk.PhotoImage(img)
        dealer_photos.append(photo)
        tk.Label(root,image=photo).grid(row=1,column=dealer_index,padx=PADX,pady=PADY, sticky="nsew")
        dealer_index += 1   
    
    if game_start or All:
        img = Image.open(f"Simple BlackJack/assest/back_card.png")
        img = img.resize((100, 200))
        photo = ImageTk.PhotoImage(img)
        dealer_photos.append(photo)
        tk.Label(root,image=photo).grid(row=1,column=1,padx=PADX,pady=PADY, sticky="nsew")  
        dealer_index += 1 
    
    root.update()  
#Flips Dealers second card
def flipcard():
    dealer_photos.pop()
    img = Image.open(f"Simple BlackJack/assest/{bj.dealer_card_file(1)}.png")
    img = img.resize((100, 200))
    photo = ImageTk.PhotoImage(img)
    dealer_photos.append(photo)
    tk.Label(root,image=photo).grid(row=1,column=1,padx=PADX,pady=PADY, sticky="nsew") 
    
    root.update()   
#Start new game       
def reset():
    global dealer_index, player_index
    dealer_index = 0
    player_index = 0
    player_photos.clear()
    dealer_photos.clear()
    clear_widget()
    enable_buttons()
    
    #initilize the game
    bj.newgame()
    p_val.set(f"{bj.player.getvalue()}")
    d_val.set(f"{bj.dealer.cards[0].value()}")
    comment.set('')
    
    card_img(All = True)
    card_img(forplayer=True)
    
    if check_21(bj.dealer):
        disable_buttons()
        comment.set("Dealer Blackjack")
        print("BlackJack")
        flipcard
        root.after(2000,reset)
    elif check_21(bj.player):
        disable_buttons()
        comment.set("Player Blackjack")
        print("BlackJack")
        flipcard()
        root.after(2000,reset)
    elif check_21(bj.dealer) and check_21(bj.player):
        disable_buttons()
        comment.set('push')
        print("BlackJack push")
        flipcard
        root.after(2000,reset)
#player stand            
def Stand():
    disable_buttons()
    
    d_val.set(f"{bj.dealer.getvalue()}")
    flipcard()
    while True:
        root.after(1000)
        if bj.dealer.getvalue() >= 17:
            break
        else:
            bj.dealer.add_card(bj.deck.deal())
            d_val.set(f"{bj.dealer.getvalue()}")
            card_img(fordealer=True)
        
    
    #Check who won
    if bj.dealer.getvalue() > 21: comment.set(f'Dealer Bust!!!\nPlayer Win!!!')
    elif bj.player.getvalue() > 21: comment.set(f"Player Bust")
    elif bj.dealer.getvalue() < bj.player.getvalue(): comment.set(f"Player Wins!!!")
    elif bj.dealer.getvalue() == bj.player.getvalue():comment.set("push")
    elif bj.dealer.getvalue() > bj.player.getvalue():comment.set("Dealer wins")  
    
    root.after(2000,reset)
#player hit
def Hit():
    bj.playerhit()
    card_img(forplayer=True)
    
    p_val.set(f"{bj.player.getvalue()}")
    
    if bj.player.getvalue() > 21:
        disable_buttons()
        comment.set(f"Player Bust")
        flipcard()
        d_val.set(f"{bj.dealer.getvalue()}")
        root.after(2000,reset)
    if bj.player.getvalue() == 21:
        Stand()

def clear_widget():
    for widget in root.winfo_children():
        widget.grid_forget()
    create_widgets()

#root.grid(baseHeight=6,baseWidth=6, widthInc=300,heightInc=300)
# Create a label (text)
Player_name = tk.Label(root, text="Player", font=("Arial", 14))
Dealer_name = tk.Label(root, text="Dealer", font=("Arial", 14))
Player_value = tk.Label(root, textvariable=p_val, font=("Arial", 14))
Dealer_value = tk.Label(root, textvariable=d_val, font=("Arial", 14))
Annoucer = tk.Label(root, textvariable=comment, font=("Arial", 14))
    
# Create buttons
stand_button = tk.Button(root, state="disabled",text="Stand", command=Stand, width=WIDTH,height=LENGTH,bg='blue',fg='white')
hit_button = tk.Button(root, state="disabled", text="Hit", command=Hit, width=WIDTH,height=LENGTH,bg='red',fg='white')
def create_widgets():
    #Place Text on the window
    Dealer_name.grid(row=0,column=1,padx=PADX,pady=PADY, sticky="nsew")
    Dealer_value.grid(row=2,column=1,padx=PADX,pady=PADY, sticky="nsew")

    Player_name.grid(row=3,column=1,padx=PADX,pady=PADY, sticky="nsew")
    Player_value.grid(row=5,column=1,padx=PADX,pady=PADY, sticky="nsew")

    Annoucer.grid(row=6,column=1,padx=PADX,pady=PADY, sticky="nsew")

    # Place buttons on the window
    stand_button.grid(row=6,column=0,padx=PADX,pady=PADY)
    hit_button.grid(row=6,column=2,padx=PADX,pady=PADY)


# Run the app
create_widgets()
reset()
root.mainloop()