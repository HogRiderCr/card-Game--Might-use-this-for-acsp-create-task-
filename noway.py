import streamlit as st
import random
#This is the card art I used gemini to generate this art
def draw_card(rank, suit):
    color = "red" if suit in ["♥", "♦"] else "black"
    card_html = f"""
    <div style="
        border: 2px solid #ccc;
        border-radius: 10px;
        width: 120px;
        height: 160px;
        display: inline-block;
        margin: 10px;
        padding: 10px;
        background-color: white;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
        color: {color};
        font-family: sans-serif;
        position: relative;">
        <div style="font-size: 20px; font-weight: bold;">{rank}</div>
        <div style="font-size: 40px; text-align: center; margin-top: 10px;">{suit}</div>
        <div style="font-size: 20px; font-weight: bold; position: absolute; bottom: 10px; right: 10px; transform: rotate(180deg);">{rank}</div>
    </div>
    """
    return card_html

st.title("Chog Card games")
#Enable me to choice which game to player there are three options
option = st.selectbox(
    'Choose an option:',
    ('Blackjack', 'High or Low',"Poker")
)



#logic for generating one cards since the other game only need on card so it check if the game is not  poker then works
if option != "Poker":
    if st.button("Hit"):
        
        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit = symbol_list[symbol_random_number]
        cards_to_show = [(random_rank,random_suit)]
        html_string = "".join(draw_card(r, s) for r, s in cards_to_show)
#I have to note that the 5 card are for the middle and need 2 cards for the player        
if option == 'Poker':
    if st.button("Play"):
        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit = symbol_list[symbol_random_number]

        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank_2 = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit_2 = symbol_list[symbol_random_number]

        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank_3 = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit_3 = symbol_list[symbol_random_number]

        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank_4 = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit_4 = symbol_list[symbol_random_number]

        card_value_list  = ["A","J","K","Q","1","2","3","4","5","6","7","8","9","10"]
        random_card_value = random.randint(0,13)
        random_rank_5 = card_value_list[random_card_value]
        symbol_list = ['♠', '♥', '♦', '♣']
        symbol_random_number = random.randint(0,3)
        random_suit_5 = symbol_list[symbol_random_number]






        cards_to_show = [(random_rank,random_suit),(random_rank_2,random_suit_2),(random_rank_3,random_suit_3),(random_rank_4,random_suit_4),(random_rank_5,random_suit_5)]
        html_string = "".join(draw_card(r, s) for r, s in cards_to_show)
        st.markdown(html_string, unsafe_allow_html=True)
  
#THis is function for the higher and lower game 
def nums_one_ten():
        if random_rank == "1" or "2" or"3"or"4"or"5"or"6"or"7"or"8"or"9"or"10":
            rank = int(random_rank)
            card_value = rank
            st.write(f"Value: {card_value}")



#THis is the higher and low logic
try:
    if option == "High or Low":
        if random_rank in ["J", "K", "Q"]:
            card_value = 10
            st.write(f"Value: {card_value}")
        elif random_rank in "A":
            card_value =1
            st.write(f"Value: {card_value}")
        else:
            nums_one_ten()
except ValueError:
    st.write("Button was not pressed.")

#This is the login and signup page logic    
st.sidebar.button("Login")
st.sidebar.button("SignUp")
st.button("Top Main Page Button")
if st.sidebar.button("Login"):
    st.title("Login page:")
    st.text_input("UserName")
    st.text_input("Password")
    st.checkbox("Label")