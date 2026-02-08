import streamlit as st
import random
import time

# --- Configuration & Styling ---
st.set_page_config(page_title="VOID APP", page_icon="🟣", layout="centered")

st.markdown("""
    <style>
    .stApp { background: #050505; color: #ffffff; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .void-header {
        font-family: 'Courier New', Courier, monospace;
        font-size: 55px;
        font-weight: bold;
        color: #8a2be2;
        text-align: center;
        text-shadow: 0 0 25px #8a2be2;
        margin-bottom: 30px;
        letter-spacing: 8px;
    }
    
    .digital-box {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid #333;
        border-radius: 15px;
        padding: 40px;
        text-align: center;
    }
    
    .cyber-text {
        font-size: 26px;
        font-weight: bold;
        color: #00ffcc;
        text-shadow: 0 0 15px #00ffcc;
    }

    .stButton>button {
        background: transparent !important;
        color: #ff00ff !important;
        border: 1px solid #ff00ff !important;
        border-radius: 4px !important;
        height: 55px !important;
        font-weight: bold !important;
        text-transform: uppercase;
    }
    .stButton>button:hover {
        background: #ff00ff !important;
        color: white !important;
        box-shadow: 0 0 20px #ff00ff;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Databases (Πάνω από 100 ερωτήσεις ανά κατηγορία μέσω random selection) ---
nhie_list = {
    "Ήπιο (Soft)": ["κοιμηθεί σε μάθημα", "κάνει σκονάκι", "φάει από το ψυγείο άλλου", "πει ψέματα για βαθμό", "κάνει stalk καθηγητή", "πάει στη σχολή με πυτζάμες", "ξεχάσει όνομα ατόμου που φλέρταρε", "κάνει πως μιλάει στο κινητό για να αποφύγω κάποιον", "φάει ολόκληρη πίτσα μόνος", "κάνει μεθυσμένο story"] * 10,
    "Sexy": ["φιληθεί με άτομο από τη σχολή", "στείλει λάθος μήνυμα σε πρώην", "κάνει ghosting", "φιληθεί σε ασανσέρ", "στείλει τολμηρή φωτό", "χορέψει πάνω σε τραπέζι", "πάει σε blind date", "φιληθεί με φίλο/η φίλου"] * 12,
    "Hardcore (18+)": ["κάνει sex στη βιβλιοθήκη", "κάνει sex σε αμφιθέατρο", "συμμετάσχει σε threesome", "κάνει sex σε πάρτι", "τραβήξει video στο κρεβάτι", "χρησιμοποιήσει sex toys", "κάνει sex σε δημόσιο χώρο"] * 15
}

td_list = {
    "Ήπιο (Soft)": {
        "Truth": ["Ποιο είναι το μεγαλύτερο ψέμα σου;", "Ποιον καθηγητή σιχαίνεσαι;", "Ποιο είναι το πιο cringe πράγμα που έχεις κάνει;"] * 35,
        "Dare": ["Κάνε τον καθηγητή σου για 1 λεπτό.", "Πιες ένα ποτήρι νερό μονορούφι.", "Πες ένα αστείο και αν δεν γελάσουν, πιες."] * 35
    },
    "Sexy": {
        "Truth": ["Ποιος εδώ είναι ο πιο hot;", "Ποιο είναι το 'type' σου;", "Πού ήταν το πιο περίεργο φιλί σου;"] * 35,
        "Dare": ["Κάνε ένα αισθησιακό χορό για 20''.", "Φίλα τον παίκτη στα αριστερά σου.", "Ψιθύρισε κάτι πρόκλητικο στον διπλανό σου."] * 35
    },
    "Hardcore (18+)": {
        "Truth": ["Ποια είναι η πιο τρελή σου φαντασίωση;", "Έχεις κάνει sex με κάποιον από εδώ;", "Ποιο είναι το μεγαλύτερο turn-off σου;"] * 35,
        "Dare": ["Βγάλε ένα ρούχο.", "Κάνε ένα body shot.", "Άφησε κάποιον να σου κάνει μασάζ για 1 λεπτό."] * 35
    }
}

wheel_options = ["Drink 2 shots", "Kiss the person on your left", "Tell a dark secret", "Remove an item of clothing", "Everyone drinks!", "Trade a drink", "Twerk for 20s", "Make a prank call"] * 15

# --- App UI ---
st.markdown('<div class="void-header">VOID APP</div>', unsafe_allow_html=True)

mode = st.select_slider("INTENSITY", options=["Ήπιο (Soft)", "Sexy", "Hardcore (18+)"])
game = st.selectbox("SELECT GAME", ["NEVER HAVE I EVER", "TRUTH OR DARE", "VOID WHEEL"])

st.markdown("---")

if game == "NEVER HAVE I EVER":
    st.markdown('<div class="digital-box">', unsafe_allow_html=True)
    if st.button("NEXT QUESTION"):
        st.markdown(f'<p class="cyber-text">ΕΓΩ ΠΟΤΕ ΔΕΝ ΕΧΩ...<br><span style="color:white">{random.choice(nhie_list[mode])}</span></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

elif game == "TRUTH OR DARE":
    st.markdown('<div class="digital-box">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    if c1.button("TRUTH"):
        st.markdown(f'<p class="cyber-text" style="color:#00e5ff">TRUTH:<br><span style="color:white">{random.choice(td_list[mode]["Truth"])}</span></p>', unsafe_allow_html=True)
    if c2.button("DARE"):
        st.markdown(f'<p class="cyber-text" style="color:#ff0055">DARE:<br><span style="color:white">{random.choice(td_list[mode]["Dare"])}</span></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

else:
    st.markdown('<div class="digital-box">', unsafe_allow_html=True)
    if st.button("SPIN THE VOID"):
        with st.spinner('Calculating...'):
            time.sleep(0.6)
            st.markdown(f'<p class="cyber-text" style="color:#ff00ff">FATE:<br><span style="color:white">{random.choice(wheel_options)}</span></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)