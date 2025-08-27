import streamlit as st
import random

# ---------------- Page Config ----------------
st.set_page_config(page_title="Tic Tac Toe 🎮", layout="centered")

# ---------------- CSS Styling ----------------
st.markdown(
    """
    <style>
        body, .stApp {
            background-color: #8B0000; /* Dark Red */
        }
        .stButton>button {
            width: 100% !important;
            height: 15vw !important;  /* responsive height */
            max-height: 120px !important;
            font-size: 5vw !important; /* responsive text */
            max-font-size: 34px !important;
            background-color: yellow !important;
            color: black !important;
            border-radius: 10px !important;
        }
        .stButton>button:hover {
            background-color: gold !important;
            color: black !important;
        }
        .restart-btn>button {
            background-color: dodgerblue !important;
            color: white !important;
            font-size: 18px !important;
            padding: 4px 10px !important;
            border-radius: 12px !important;
        }
        .restart-btn>button:hover {
            background-color: lightgreen !important;
            color: black !important;
        }
        .title {
            color: white;
            font-size: 36px;
            font-weight: bold;
            text-align: center;
            flex: 1;
        }
        .winner {
            font-size: 28px;
            font-weight: bold;
            color: yellow;
            text-align: center;
            margin-top: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- Sounds ----------------
SOUND_HTML = """
<audio id="win" src="https://actions.google.com/sounds/v1/cartoon/clang_and_wobble.ogg"></audio>
<audio id="lose" src="https://actions.google.com/sounds/v1/cartoon/wood_plank_flicks.ogg"></audio>
<script>
function playWin(){ document.getElementById('win').play(); }
function playLose(){ document.getElementById('lose').play(); }
</script>
"""
st.markdown(SOUND_HTML, unsafe_allow_html=True)
def play_win(): st.markdown("<script>playWin()</script>", unsafe_allow_html=True)
def play_lose(): st.markdown("<script>playLose()</script>", unsafe_allow_html=True)

# ---------------- Session States ----------------
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
if "turn" not in st.session_state:
    st.session_state.turn = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None
if "coins" not in st.session_state:
    st.session_state.coins = {"X": 0, "O": 0}
if "mode" not in st.session_state:
    st.session_state.mode = "2P"  # Default 2 player mode

# ---------------- Functions ----------------
def check_winner(board):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None

def ai_move():
    empty = [i for i, v in enumerate(st.session_state.board) if v == ""]
    if empty:
        return random.choice(empty)
    return None

def restart_game():
    st.session_state.board = [""] * 9
    st.session_state.turn = "X"
    st.session_state.winner = None

# ---------------- Header (Title + Restart) ----------------
col1, col2 = st.columns([5,1])
with col1:
    st.markdown("<div class='title'>🎮 Tic Tac Toe 🎮</div>", unsafe_allow_html=True)
with col2:
    st.markdown('<div class="restart-btn">', unsafe_allow_html=True)
    if st.button("🔁"):
        restart_game()
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- Winner Message Above ----------------
if st.session_state.winner:
    st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# ---------------- Game Mode ----------------
mode = st.radio("🎮 Choose Mode", ["2P", "vs AI"], horizontal=True)
st.session_state.mode = mode

# ---------------- Responsive Game Board ----------------
for i in range(3):
    cols = st.columns(3, gap="small")
    for j in range(3):
        idx = i*3+j
        with cols[j]:
            if st.button(st.session_state.board[idx] or " ", key=idx):
                if not st.session_state.board[idx] and not st.session_state.winner:
                    st.session_state.board[idx] = st.session_state.turn
                    st.session_state.winner = check_winner(st.session_state.board)

                    if st.session_state.winner:
                        st.session_state.coins[st.session_state.winner] += 10
                        play_win()
                    else:
                        st.session_state.turn = "O" if st.session_state.turn == "X" else "X"

                        if st.session_state.mode == "vs AI" and st.session_state.turn == "O":
                            ai_idx = ai_move()
                            if ai_idx is not None:
                                st.session_state.board[ai_idx] = "O"
                                st.session_state.winner = check_winner(st.session_state.board)
                                if st.session_state.winner:
                                    st.session_state.coins[st.session_state.winner] += 10
                                    play_lose()
                                else:
                                    st.session_state.turn = "X"

# ---------------- Winner Message Below ----------------
if st.session_state.winner:
    st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# ---------------- Show Coins ----------------
st.markdown(
    f"<div class='winner'>💰 Coins → X: {st.session_state.coins['X']} | O: {st.session_state.coins['O']}</div>",
    unsafe_allow_html=True
)




















# import streamlit as st
# import random

# # Page config
# st.set_page_config(page_title="Tic Tac Toe 🎮", layout="centered")

# # Background & Button Styling
# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #8B0000; /* Dark Red */
#         }
#         .stApp {
#             background-color: #8B0000; /* Dark Red */
#         }
#         .stButton>button {
#             width: 100%;
#             height: 80px;
#             font-size: 34px;
#             background-color: yellow !important;
#             color: black !important;
#             border-radius: 10px;
#         }
#         .stButton>button:hover {
#             background-color: gold !important;
#             color: black !important;
#         }
#         .restart-btn>button {
#             background-color: dodgerblue !important;
#             color: white !important;
#             font-size: 18px !important;
#             padding: 4px 10px !important;
#             border-radius: 12px;
#         }
#         .restart-btn>button:hover {
#             background-color: lightgreen !important;
#             color: black !important;
#         }
#         .title {
#             color: white;
#             font-size: 36px;
#             font-weight: bold;
#             text-align: center;
#             flex: 1;
#         }
#         .winner {
#             font-size: 28px;
#             font-weight: bold;
#             color: yellow;
#             text-align: center;
#             margin-top: 10px;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # 🔊 Sound support using HTML <audio>
# SOUND_HTML = """
# <audio id="win" src="https://actions.google.com/sounds/v1/cartoon/clang_and_wobble.ogg"></audio>
# <audio id="lose" src="https://actions.google.com/sounds/v1/cartoon/wood_plank_flicks.ogg"></audio>
# <script>
# function playWin(){ document.getElementById('win').play(); }
# function playLose(){ document.getElementById('lose').play(); }
# </script>
# """
# st.markdown(SOUND_HTML, unsafe_allow_html=True)

# def play_win(): 
#     st.markdown("<script>playWin()</script>", unsafe_allow_html=True)

# def play_lose(): 
#     st.markdown("<script>playLose()</script>", unsafe_allow_html=True)

# # Session states
# if "board" not in st.session_state:
#     st.session_state.board = [""] * 9
# if "turn" not in st.session_state:
#     st.session_state.turn = "X"
# if "winner" not in st.session_state:
#     st.session_state.winner = None
# if "coins" not in st.session_state:
#     st.session_state.coins = {"X": 0, "O": 0}
# if "mode" not in st.session_state:
#     st.session_state.mode = "2P"  # Default 2 player mode

# # Check winner
# def check_winner(board):
#     wins = [(0,1,2),(3,4,5),(6,7,8),
#             (0,3,6),(1,4,7),(2,5,8),
#             (0,4,8),(2,4,6)]
#     for a,b,c in wins:
#         if board[a] and board[a] == board[b] == board[c]:
#             return board[a]
#     return None

# # AI move (random for now)
# def ai_move():
#     empty = [i for i, v in enumerate(st.session_state.board) if v == ""]
#     if empty:
#         return random.choice(empty)
#     return None

# # Restart game
# def restart_game():
#     st.session_state.board = [""] * 9
#     st.session_state.turn = "X"
#     st.session_state.winner = None

# # ---------- Header row (Title + Restart) ----------
# col1, col2 = st.columns([5,1])
# with col1:
#     st.markdown("<div class='title'>🎮 Tic Tac Toe 🎮</div>", unsafe_allow_html=True)
# with col2:
#     st.markdown('<div class="restart-btn">', unsafe_allow_html=True)
#     if st.button("🔁"):
#         restart_game()
#     st.markdown('</div>', unsafe_allow_html=True)

# # Winner message (above board too)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Game Mode Selection
# mode = st.radio("🎮 Choose Mode", ["2P", "vs AI"], horizontal=True)
# st.session_state.mode = mode

# # Game board UI
# cols = st.columns(3)
# for i in range(3):
#     for j in range(3):
#         idx = i * 3 + j
#         with cols[j]:
#             if st.button(st.session_state.board[idx] or " ", key=idx):
#                 if not st.session_state.board[idx] and not st.session_state.winner:
#                     st.session_state.board[idx] = st.session_state.turn
#                     st.session_state.winner = check_winner(st.session_state.board)

#                     if st.session_state.winner:
#                         st.session_state.coins[st.session_state.winner] += 10
#                         play_win()
#                     else:
#                         # Switch turns
#                         st.session_state.turn = "O" if st.session_state.turn == "X" else "X"

#                         # AI Turn
#                         if st.session_state.mode == "vs AI" and st.session_state.turn == "O":
#                             ai_idx = ai_move()
#                             if ai_idx is not None:
#                                 st.session_state.board[ai_idx] = "O"
#                                 st.session_state.winner = check_winner(st.session_state.board)
#                                 if st.session_state.winner:
#                                     st.session_state.coins[st.session_state.winner] += 10
#                                     play_lose()
#                                 else:
#                                     st.session_state.turn = "X"

# # Winner message (below board too)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Show coins
# st.markdown(
#     f"<div class='winner'>💰 Coins → X: {st.session_state.coins['X']} | O: {st.session_state.coins['O']}</div>",
#     unsafe_allow_html=True
# )























# import streamlit as st 
# import random
# import pygame

# # Initialize pygame mixer for sounds
# pygame.mixer.init()

# # Load sound files (replace with your own .mp3 or .wav paths if needed)
# WIN_SOUND = "yeah.mp3"
# LOSE_SOUND = "oops.mp3"

# # Page config
# st.set_page_config(page_title="Tic Tac Toe 🎮", layout="centered")

# # Background & Button Styling
# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #8B0000; /* Dark Red */
#         }
#         .stApp {
#             background-color: #8B0000; /* Dark Red */
#         }
#         .stButton>button {
#             width: 100%;
#             height: 80px;
#             font-size: 34px;
#             background-color: yellow !important;
#             color: black !important;
#             border-radius: 10px;
#         }
#         .stButton>button:hover {
#             background-color: gold !important;
#             color: black !important;
#         }
#         .restart-btn>button {
#             background-color: dodgerblue !important;
#             color: white !important;
#             font-size: 18px !important;
#             padding: 4px 10px !important;
#             border-radius: 12px;
#         }
#         .restart-btn>button:hover {
#             background-color: lightgreen !important;
#             color: black !important;
#         }
#         .title {
#             color: white;
#             font-size: 36px;
#             font-weight: bold;
#             text-align: center;
#             flex: 1;
#         }
#         .winner {
#             font-size: 28px;
#             font-weight: bold;
#             color: yellow;
#             text-align: center;
#             margin-top: 10px;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # Session states
# if "board" not in st.session_state:
#     st.session_state.board = [""] * 9
# if "turn" not in st.session_state:
#     st.session_state.turn = "X"
# if "winner" not in st.session_state:
#     st.session_state.winner = None
# if "coins" not in st.session_state:
#     st.session_state.coins = {"X": 0, "O": 0}
# if "mode" not in st.session_state:
#     st.session_state.mode = "2P"  # Default 2 player mode

# # Check winner
# def check_winner(board):
#     wins = [(0,1,2),(3,4,5),(6,7,8),
#             (0,3,6),(1,4,7),(2,5,8),
#             (0,4,8),(2,4,6)]
#     for a,b,c in wins:
#         if board[a] and board[a] == board[b] == board[c]:
#             return board[a]
#     return None

# # AI move (random for now)
# def ai_move():
#     empty = [i for i, v in enumerate(st.session_state.board) if v == ""]
#     if empty:
#         return random.choice(empty)
#     return None

# # Restart game
# def restart_game():
#     st.session_state.board = [""] * 9
#     st.session_state.turn = "X"
#     st.session_state.winner = None

# # ---------- Header row (Title + Restart) ----------
# col1, col2 = st.columns([5,1])
# with col1:
#     st.markdown("<div class='title'>🎮 Tic Tac Toe 🎮</div>", unsafe_allow_html=True)
# with col2:
#     st.markdown('<div class="restart-btn">', unsafe_allow_html=True)
#     if st.button("🔁"):
#         restart_game()
#     st.markdown('</div>', unsafe_allow_html=True)

# # Winner message (above board too)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Game Mode Selection
# mode = st.radio("🎮 Choose Mode", ["2P", "vs AI"], horizontal=True)
# st.session_state.mode = mode

# # Game board UI
# cols = st.columns(3)
# for i in range(3):
#     for j in range(3):
#         idx = i * 3 + j
#         with cols[j]:
#             if st.button(st.session_state.board[idx] or " ", key=idx):
#                 if not st.session_state.board[idx] and not st.session_state.winner:
#                     st.session_state.board[idx] = st.session_state.turn
#                     st.session_state.winner = check_winner(st.session_state.board)

#                     if st.session_state.winner:
#                         st.session_state.coins[st.session_state.winner] += 10
#                         try:
#                             pygame.mixer.music.load(WIN_SOUND)
#                             pygame.mixer.music.play()
#                         except:
#                             pass
#                     else:
#                         # Switch turns
#                         st.session_state.turn = "O" if st.session_state.turn == "X" else "X"

#                         # AI Turn
#                         if st.session_state.mode == "vs AI" and st.session_state.turn == "O":
#                             ai_idx = ai_move()
#                             if ai_idx is not None:
#                                 st.session_state.board[ai_idx] = "O"
#                                 st.session_state.winner = check_winner(st.session_state.board)
#                                 if st.session_state.winner:
#                                     st.session_state.coins[st.session_state.winner] += 10
#                                     try:
#                                         pygame.mixer.music.load(LOSE_SOUND)
#                                         pygame.mixer.music.play()
#                                     except:
#                                         pass
#                                 else:
#                                     st.session_state.turn = "X"

# # Winner message (below board too)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Show coins
# st.markdown(
#     f"<div class='winner'>💰 Coins → X: {st.session_state.coins['X']} | O: {st.session_state.coins['O']}</div>",
#     unsafe_allow_html=True
# )































# import streamlit as st
# import random
# import pygame

# # Initialize pygame mixer for sounds
# pygame.mixer.init()

# # Load sound files (replace with your own .mp3 or .wav paths if needed)
# WIN_SOUND = "yeah.mp3"
# LOSE_SOUND = "oops.mp3"

# # Page config
# st.set_page_config(page_title="Tic Tac Toe 🎮", layout="centered")

# # Background & Button Styling
# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #8B0000; /* Dark Red */
#         }
#         .stButton>button {
#             width: 100%;
#             height: 80px;
#             font-size: 34px;
#             background-color: yellow !important;
#             color: black !important;
#             border-radius: 10px;
#         }
                           
#         .restart-btn>button {
#             background-color: lightgreen !important;
#             color: black !important;
#             font-size: 26px !important;
#             padding: 5px 15px !important;
#             border-radius: 20px;
#         }
#         .winner {
#             font-size: 28px;
#             font-weight: bold;
#             color: red;
#             text-align: center;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # Session states
# if "board" not in st.session_state:
#     st.session_state.board = [""] * 9
# if "turn" not in st.session_state:
#     st.session_state.turn = "X"
# if "winner" not in st.session_state:
#     st.session_state.winner = None
# if "coins" not in st.session_state:
#     st.session_state.coins = {"X": 0, "O": 0}
# if "mode" not in st.session_state:
#     st.session_state.mode = "2P"  # Default 2 player mode


# # Check winner
# def check_winner(board):
#     wins = [(0,1,2),(3,4,5),(6,7,8),
#             (0,3,6),(1,4,7),(2,5,8),
#             (0,4,8),(2,4,6)]
#     for a,b,c in wins:
#         if board[a] and board[a] == board[b] == board[c]:
#             return board[a]
#     return None


# # AI move (random for now)
# def ai_move():
#     empty = [i for i, v in enumerate(st.session_state.board) if v == ""]
#     if empty:
#         return random.choice(empty)
#     return None


# # Restart game
# def restart_game():
#     st.session_state.board = [""] * 9
#     st.session_state.turn = "X"
#     st.session_state.winner = None


# # Restart button small and at top
# st.markdown('<div class="restart-btn">', unsafe_allow_html=True)
# if st.button("🔁 Restart"):
#     restart_game()
# st.markdown('</div>', unsafe_allow_html=True)

# # Winner message (above)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Game Mode Selection
# mode = st.radio("🎮 Choose Mode", ["2P", "vs AI"], horizontal=True)
# st.session_state.mode = mode

# # Game board UI
# cols = st.columns(3)
# for i in range(3):
#     for j in range(3):
#         idx = i * 3 + j
#         with cols[j]:
#             if st.button(st.session_state.board[idx] or " ", key=idx):
#                 if not st.session_state.board[idx] and not st.session_state.winner:
#                     st.session_state.board[idx] = st.session_state.turn
#                     st.session_state.winner = check_winner(st.session_state.board)

#                     if st.session_state.winner:
#                         st.session_state.coins[st.session_state.winner] += 10
#                         try:
#                             pygame.mixer.music.load(WIN_SOUND)
#                             pygame.mixer.music.play()
#                         except:
#                             pass
#                     else:
#                         # Switch turns
#                         st.session_state.turn = "O" if st.session_state.turn == "X" else "X"

#                         # AI Turn
#                         if st.session_state.mode == "vs AI" and st.session_state.turn == "O":
#                             ai_idx = ai_move()
#                             if ai_idx is not None:
#                                 st.session_state.board[ai_idx] = "O"
#                                 st.session_state.winner = check_winner(st.session_state.board)
#                                 if st.session_state.winner:
#                                     st.session_state.coins[st.session_state.winner] += 10
#                                     try:
#                                         pygame.mixer.music.load(LOSE_SOUND)
#                                         pygame.mixer.music.play()
#                                     except:
#                                         pass
#                                 else:
#                                     st.session_state.turn = "X"

# # Winner message (below board too)
# if st.session_state.winner:
#     st.markdown(f'<div class="winner">🏆 {st.session_state.winner} wins! +10 coins 🎉</div>', unsafe_allow_html=True)

# # Show coins
# st.markdown(
#     f"<div class='winner'>💰 Coins → X: {st.session_state.coins['X']} | O: {st.session_state.coins['O']}</div>",
#     unsafe_allow_html=True
# )


















# # import streamlit as st
# # import random

# # 🎵 Small base64 beep sound (built-in)
# beep_sound = """
# <audio id="beep" src="https://actions.google.com/sounds/v1/cartoon/wood_plank_flicks.ogg"></audio>
# <script>
# function playBeep() {
#     var audio = document.getElementById('beep');
#     audio.play();
# }
# </script>
# """

# st.markdown(beep_sound, unsafe_allow_html=True)

# # 🎨 Custom CSS for background + button styling
# st.markdown("""
#     <style>
#         body {
#             background-color: #8B0000; /* Dark Red */
#             color: white;
#         }
#         .stApp {
#             background-color: #8B0000; /* Dark Red for main app */
#             color: white;
#         }
#         div.stButton > button:first-child {
#             background-color: #32CD32; /* Light Green */
#             color: black;
#             font-weight: bold;
#             border-radius: 12px;
#             padding: 10px 20px;
#         }
#         div.stButton > button:first-child:hover {
#             background-color: #1E90FF; /* Blue on hover */
#             color: white;
#         }
#     </style>
# """, unsafe_allow_html=True)

# # 🎮 Tic Tac Toe Class
# class TicTacToe:
#     def __init__(self):
#         self.board = [""] * 9
#         self.current_player = "X"

#     def make_move(self, idx):
#         if self.board[idx] == "":
#             self.board[idx] = self.current_player
#             self.current_player = "O" if self.current_player == "X" else "X"
#             return True
#         return False

#     def check_winner(self):
#         wins = [(0,1,2),(3,4,5),(6,7,8),
#                 (0,3,6),(1,4,7),(2,5,8),
#                 (0,4,8),(2,4,6)]
#         for a,b,c in wins:
#             if self.board[a] != "" and self.board[a] == self.board[b] == self.board[c]:
#                 return self.board[a]
#         if "" not in self.board:
#             return "Draw"
#         return None

#     def reset_game(self):
#         self.board = [""] * 9
#         self.current_player = "X"

# # Keep game state
# if "game" not in st.session_state:
#     st.session_state.game = TicTacToe()

# game = st.session_state.game

# st.title("🎮 Tic Tac Toe with Emojis 😎")

# # Game board
# cols = st.columns(3)
# for i in range(9):
#     if cols[i % 3].button(game.board[i] if game.board[i] else "⬜", key=f"cell{i}", on_click=lambda idx=i: [game.make_move(idx), st.markdown("<script>playBeep()</script>", unsafe_allow_html=True)]):
#         pass

# # Winner check
# winner = game.check_winner()
# if winner:
#     if winner == "Draw":
#         st.success("🤝 It's a Draw!")
#     else:
#         st.success(f"🎉 Player {winner} Wins!")

# # Restart button
# if st.button("🔄 Restart Game"):
#     game.reset_game()
#     st.rerun()

























# import streamlit as st
# import random

# # ---------- Custom CSS for Dark Red Theme ----------
# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #1a0000; /* Dark red background */
#             color: #ffffff;
#         }
#         .cell-btn > button {
#             background-color: #222; /* dark cells */
#             color: white;
#             border-radius: 12px;
#             font-size: 32px;
#             font-weight: bold;
#             padding: 25px;
#             margin: 5px;
#             border: 3px solid #ff3333;
#             transition: 0.3s;
#             height: 90px;
#             width: 90px;
#         }
#         .cell-btn > button:hover {
#             background-color: #ff3333;
#             color: black;
#         }
#         .restart-btn > button {
#             background-color: #33ccff; /* light blue */
#             color: black;
#             font-size: 20px;
#             font-weight: bold;
#             padding: 12px 24px;
#             border-radius: 10px;
#             margin-top: 15px;
#             border: 2px solid white;
#         }
#         .restart-btn > button:hover {
#             background-color: #99ff99; /* light green on hover */
#             color: black;
#         }
#         .winner {
#             color: #00ff99;
#             font-size: 28px;
#             font-weight: bold;
#             text-align: center;
#         }
#         .draw {
#             color: #ffcc00;
#             font-size: 28px;
#             font-weight: bold;
#             text-align: center;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ---------- JavaScript for Button Click Sound ----------
# click_sound = """
#     <script>
#     function playClickSound() {
#         var audio = new Audio("https://www.soundjay.com/buttons/button-3.mp3");
#         audio.play();
#     }
#     </script>
# """
# st.markdown(click_sound, unsafe_allow_html=True)

# def play_sound():
#     st.markdown("<script>playClickSound()</script>", unsafe_allow_html=True)

# # ---------- Game Logic ----------
# class TicTacToe:
#     def __init__(self):
#         if "board" not in st.session_state:
#             st.session_state.board = [' '] * 9
#             st.session_state.current_player = 'X'
#             st.session_state.game_over = False
#             st.session_state.mode = "Player vs Player"

#     def reset_game(self):
#         st.session_state.board = [' '] * 9
#         st.session_state.current_player = 'X'
#         st.session_state.game_over = False

#     def check_winner(self):
#         b = st.session_state.board
#         combos = [(0,1,2),(3,4,5),(6,7,8),
#                   (0,3,6),(1,4,7),(2,5,8),
#                   (0,4,8),(2,4,6)]
#         for (x,y,z) in combos:
#             if b[x] == b[y] == b[z] != ' ':
#                 return True
#         return False

#     def check_draw(self):
#         return ' ' not in st.session_state.board

#     def make_move(self, i):
#         if not st.session_state.game_over and st.session_state.board[i] == ' ':
#             st.session_state.board[i] = st.session_state.current_player
#             play_sound()  # 🔊 play sound on click
#             if self.check_winner():
#                 st.session_state.game_over = True
#                 winner = "❌ Player X" if st.session_state.current_player == "X" else "⭕ Player O"
#                 st.markdown(f"<p class='winner'>🏆 {winner} Wins!</p>", unsafe_allow_html=True)
#             elif self.check_draw():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='draw'>🤝 It's a Draw!</p>", unsafe_allow_html=True)
#             else:
#                 st.session_state.current_player = 'O' if st.session_state.current_player == 'X' else 'X'
#                 if st.session_state.mode == "Player vs AI" and st.session_state.current_player == 'O':
#                     self.ai_move()

#     def ai_move(self):
#         available = [i for i, v in enumerate(st.session_state.board) if v == ' ']
#         if available:
#             move = random.choice(available)  # simple AI
#             st.session_state.board[move] = 'O'
#             play_sound()
#             if self.check_winner():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='winner'>🤖 AI (⭕) Wins!</p>", unsafe_allow_html=True)
#             elif self.check_draw():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='draw'>🤝 It's a Draw!</p>", unsafe_allow_html=True)
#             else:
#                 st.session_state.current_player = 'X'

#     def draw_board(self):
#         cols = st.columns(3)
#         for i in range(9):
#             cell_value = st.session_state.board[i]
#             emoji = "❌" if cell_value == "X" else "⭕" if cell_value == "O" else " "
#             if cols[i % 3].button(emoji, key=f"cell-{i}", help=f"Cell {i+1}", use_container_width=True):
#                 self.make_move(i)
#             if i % 3 == 2 and i != 8:
#                 cols = st.columns(3)


# # ---------- UI ----------
# st.title("🎮 Tic Tac Toe (Dark Red Edition)")

# # Mode selection
# mode = st.radio("Choose Mode:", ["Player vs Player", "Player vs AI"])
# st.session_state.mode = mode

# game = TicTacToe()
# game.draw_board()

# # Restart button styled
# if st.container().button("🔄 Restart Game", key="restart", help="Start Over", use_container_width=False):
#     game.reset_game()
#     st.rerun()




















# import streamlit as st
# import random

# # ---------- CSS for Styling ----------
# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #121212; /* Dark background */
#             color: #ffffff;
#         }
#         .stButton>button {
#             background-color: #1f3b4d;
#             color: white;
#             border-radius: 10px;
#             font-size: 24px;
#             padding: 25px;
#             margin: 5px;
#             border: 2px solid #00ffcc;
#             transition: 0.3s;
#             height: 80px;
#             width: 80px;
#         }
#         .stButton>button:hover {
#             background-color: #00bcd4;
#             color: black;
#         }
#         .winner {
#             color: #4CAF50;
#             font-size: 28px;
#             font-weight: bold;
#             text-align: center;
#         }
#         .draw {
#             color: #f44336;
#             font-size: 28px;
#             font-weight: bold;
#             text-align: center;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ---------- Game Logic ----------
# class TicTacToe:
#     def __init__(self):
#         if "board" not in st.session_state:
#             st.session_state.board = [' '] * 9
#             st.session_state.current_player = 'X'
#             st.session_state.game_over = False
#             st.session_state.mode = "Player vs Player"

#     def reset_game(self):
#         st.session_state.board = [' '] * 9
#         st.session_state.current_player = 'X'
#         st.session_state.game_over = False

#     def check_winner(self):
#         b = st.session_state.board
#         combos = [(0,1,2),(3,4,5),(6,7,8),
#                   (0,3,6),(1,4,7),(2,5,8),
#                   (0,4,8),(2,4,6)]
#         for (x,y,z) in combos:
#             if b[x] == b[y] == b[z] != ' ':
#                 return True
#         return False

#     def check_draw(self):
#         return ' ' not in st.session_state.board

#     def make_move(self, i):
#         if not st.session_state.game_over and st.session_state.board[i] == ' ':
#             st.session_state.board[i] = st.session_state.current_player
#             if self.check_winner():
#                 st.session_state.game_over = True
#                 winner = "❌ Player X" if st.session_state.current_player == "X" else "⭕ Player O"
#                 st.markdown(f"<p class='winner'>🏆 {winner} Wins!</p>", unsafe_allow_html=True)
#             elif self.check_draw():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='draw'>🤝 It's a Draw!</p>", unsafe_allow_html=True)
#             else:
#                 st.session_state.current_player = 'O' if st.session_state.current_player == 'X' else 'X'

#                 # If AI mode and AI's turn
#                 if st.session_state.mode == "Player vs AI" and st.session_state.current_player == 'O':
#                     self.ai_move()

#     def ai_move(self):
#         available = [i for i, v in enumerate(st.session_state.board) if v == ' ']
#         if available:
#             move = random.choice(available)  # simple random AI
#             st.session_state.board[move] = 'O'
#             if self.check_winner():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='winner'>🤖 AI (⭕) Wins!</p>", unsafe_allow_html=True)
#             elif self.check_draw():
#                 st.session_state.game_over = True
#                 st.markdown("<p class='draw'>🤝 It's a Draw!</p>", unsafe_allow_html=True)
#             else:
#                 st.session_state.current_player = 'X'

#     def draw_board(self):
#         cols = st.columns(3)
#         for i in range(9):
#             cell_value = st.session_state.board[i]
#             emoji = "❌" if cell_value == "X" else "⭕" if cell_value == "O" else " "
#             if cols[i % 3].button(emoji, key=f"cell-{i}"):
#                 self.make_move(i)
#             if i % 3 == 2 and i != 8:
#                 cols = st.columns(3)


# # ---------- UI ----------
# st.title("🎮 Tic Tac Toe Game")

# # Mode selection
# mode = st.radio("Choose Mode:", ["Player vs Player", "Player vs AI"])
# st.session_state.mode = mode

# game = TicTacToe()
# game.draw_board()



# if st.button("🔄 Restart Game"):
#     game.reset_game()
#     st.experimental_rerun()

























# import streamlit as st
# from scheduler import TaskScheduler

# # Use session state so tasks are not lost when button is clicked
# if "scheduler" not in st.session_state:
#     st.session_state.scheduler = TaskScheduler()

# st.title("🕒 Time Management Game")

# task = st.text_input("✍️ Enter a Task:")
# if st.button("➕ Add Task"):
#     if task.strip():
#         st.session_state.scheduler.add_task(task)
#         st.success(f"Task '{task}' added!")

# if st.button("📋 Show Tasks"):
#     tasks = st.session_state.scheduler.get_tasks()
#     if tasks:
#         for i, t in enumerate(tasks, start=1):
#             st.write(f"✅ Task {i}: {t}")
#     else:
#         st.info("No tasks added yet!")
