

import random
import streamlit as st
def play_game():
    # Initialize session state variables
    if "number" not in st.session_state:
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempt = 0
        st.session_state.message = ""

    st.title("🎯 Number Guessing Game")
    st.write("Guess a number between 1 and 100")

    # Input box for user guess
    guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

    # Button to submit guess
    if st.button("Submit Guess"):
        st.session_state.attempt += 1
        if guess > st.session_state.number:
            st.session_state.message = "Your guess is too high!"
        elif guess < st.session_state.number:
            st.session_state.message = "Your guess is too low!"
        else:
            st.session_state.message = f"🎉 You won in {st.session_state.attempt} attempts!"
            # Reset game
            st.session_state.number = random.randint(1, 100)
            st.session_state.attempt = 0

    # Display feedback
    st.write(st.session_state.message)

# Run the game
play_game()
