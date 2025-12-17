from monty_hall import  simulate_game
import time
import streamlit as st

st.image('./image/banner.png')
num_games = st.number_input('Enter number of games to simulate',
                            1,100000,
                            100
)

col1, col2 =st.columns(2)

col1.subheader('Win Percentage Without Switching')
col2.subheader('Win Percentage With Switching')

chart1 = col1.line_chart(x=None, y=None)
chart2 = col2.line_chart(x=None, y=None)

wins_no_switch = 0
wins_switch = 0

for i in range(num_games):
    num_win_with, num_win_without =simulate_game(1)
    wins_no_switch += num_win_without
    wins_switch += num_win_with
    chart1.add_rows([wins_no_switch / (i+1)] )
    chart2.add_rows([wins_switch / (i+1)] )

    time.sleep(0.01)


