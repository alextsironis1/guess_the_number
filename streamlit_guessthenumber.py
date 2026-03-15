import streamlit as st
import random

# Αρχικοποίηση τυχαίου αριθμού
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 50)

# Αρχικοποίηση guess
if "guess" not in st.session_state:
    st.session_state.guess = 0

wishes = [ 
    "Να έχεις μια υπέροχη μέρα!",
    "Όλα τα όνειρά σου να γίνουν πραγματικότητα!",
    "Χαρά και ευτυχία πάντα μαζί σου!",
    "Καλή τύχη σε όλα όσα κάνεις!",
    "Να ζήσεις με υγεία και χαμόγελα!",
    "Κάθε μέρα να σου φέρνει νέες χαρές!",
    "Να είσαι πάντα αισιόδοξος και δυνατός!",
    "Ό,τι καλύτερο για σένα σήμερα και πάντα!",
    "Να έχεις δημιουργικές και γεμάτες στιγμές!",
    "Η ζωή να σου χαρίζει υπέροχες εκπλήξεις!"
]

# Εισαγωγή αριθμού
st.session_state.guess = st.number_input("Μάντεψε τον αριθμό από 1 έως 50:", min_value=1, max_value=50, step=1)

# Κουμπί υποβολής
if st.button("Υποβολή"):
    if st.session_state.guess < st.session_state.number:
        st.write("Higher")
    elif st.session_state.guess > st.session_state.number:
        st.write("Lower")
    else:
        st.write("Συγχαρητήρια! Ορίστε η ευχή σου:")
        st.write(random.choice(wishes))
        # Νέος αριθμός για επόμενο παιχνίδι
        st.session_state.number = random.randint(1, 50)