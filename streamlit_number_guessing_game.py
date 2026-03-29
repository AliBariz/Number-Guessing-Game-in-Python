import streamlit as st
import random

def main():
    st.title("🎯 Number Guessing Game")

    # Initialize session state
    if 'secret_number' not in st.session_state:
        st.session_state.secret_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.message = "I'm thinking of a number between 1 and 100. Can you guess it?"

    st.write(st.session_state.message)

    # Display number of attempts
    st.write(f"Attempts: {st.session_state.attempts}")

    # Input for the user's guess
    guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1, key="guess_input")

    # Button to submit the guess
    if st.button("Submit Guess") and not st.session_state.game_over and guess != 0:
        st.session_state.attempts += 1

        if guess < st.session_state.secret_number:
            st.session_state.message = f"Too low! Your guess ({guess}) is lower than the secret number. Try a higher number."
        elif guess > st.session_state.secret_number:
            st.session_state.message = f"Too high! Your guess ({guess}) is higher than the secret number. Try a lower number."
        else:
            st.session_state.message = f"🎉 Congratulations! You guessed it! The secret number was {st.session_state.secret_number}. You got it in {st.session_state.attempts} attempts!"
            st.session_state.game_over = True

        # Rerun to update the message immediately
        st.rerun()

    # Button to restart the game
    if st.button("Restart Game"):
        st.session_state.secret_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.message = "I'm thinking of a new number between 1 and 100. Can you guess it!"

        # Clear the input field
        st.rerun()

if __name__ == "__main__":
    main()