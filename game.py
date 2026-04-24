import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from PIL import Image, ImageTk
import random


class FancyTicTacToe:
    def __init__(self, root):    # constructor
        self.root = root
        self.root.title("Fancy Tic Tac Toe")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#854B85")

        # Load background image
        self.bg_img = Image.open("bg/background1.png")
        self.bg_img = self.bg_img.resize((self.root.winfo_screenwidth(), self.root.winfo_screenheight()))
        self.bg_photo = ImageTk.PhotoImage(self.bg_img)

        # Persistent Restart button
        self.restart_button = tk.Button(
            self.root, text="🔄 Restart Game", font=("Comic Sans MS", 16, "bold"),
            bg="#ffb6c1", fg="#000", command=self.restart_game
        )
        self.restart_button.place_forget()  # hide initially

        # Persistent Back to Menu button
        self.back_button = tk.Button(
            self.root, text="← Back to Menu", font=("Helvetica", 14),
            bg="#333", fg="white", command=self.show_welcome_screen
        )
        self.back_button.place_forget()  # hide initially

        # Show welcome screen
        self.show_welcome_screen()

    # ------------------- Welcome Screen -------------------
    def show_welcome_screen(self):
        self.clear_screen()
        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        title = tk.Label(self.root, text="✨ Tic Tac Toe ✨", font=("Courier", 48, "bold"),
                         fg="#000000", bg="#854B85")
        title.pack(pady=60)

        frame = tk.Frame(self.root, bg="#000000")
        frame.pack(pady=40)

        style = ttk.Style()
        style.configure("TButton", font=("Helvetica", 18), padding=10)
        style.map("TButton",
                  foreground=[('!active', '#ffffff'), ('active', '#ff69b4')],
                  background=[('!active', '#444'), ('active', '#666')])

        ttk.Button(frame, text="🎮 Play with Friend", command=self.go_to_symbol_selection).grid(row=0, column=0, padx=20, pady=20)
        ttk.Button(frame, text="🤖 Play with Computer", command=self.start_vs_computer).grid(row=1, column=0, padx=20, pady=20)

        tk.Button(self.root, text="❌ Exit", command=self.root.destroy,
                  font=("Helvetica", 14), bg="#ff4444", fg="white", relief="flat").pack(side="bottom", pady=20)

    # ------------------- Symbol Selection -------------------
    def go_to_symbol_selection(self):
        self.clear_screen()
        tk.Label(self.root, text="🎨 Choose Your Symbols", font=("Helvetica", 30, "bold"),
                 bg="#000000", fg="#00e6e6").pack(pady=40)

        self.player1_symbol = None
        self.player2_symbol = None
        self.selected_label = tk.Label(self.root, text="", font=("Helvetica", 18), bg="#000000", fg="white")
        self.selected_label.pack(pady=10)

        symbols = ['🐱', '🐶', '🐭', '🐰', '🐝', '🦊', '🐸', '🐼']
        frame = tk.Frame(self.root, bg="#000000")
        frame.pack()

        self.symbol_buttons = []
        for i, sym in enumerate(symbols):
            btn = tk.Button(frame, text=sym, font=("Helvetica", 30), width=3, bg="#222", fg="white",
                            command=lambda s=sym: self.select_symbol(s))
            btn.grid(row=i // 4, column=i % 4, padx=20, pady=20)
            self.symbol_buttons.append(btn)

        self.start_btn = tk.Button(self.root, text="▶ Start Game", font=("Helvetica", 18),
                                   bg="#4CAF50", fg="white", state="disabled", command=self.start_game)
        self.start_btn.pack(pady=20)

        tk.Button(self.root, text="← Back", font=("Helvetica", 14),
                  bg="#333", fg="white", command=self.show_welcome_screen).pack()

        self.turn_selecting = 1  # Player 1 goes first

    def select_symbol(self, symbol):
        if self.turn_selecting == 1:
            self.player1_symbol = symbol
            self.turn_selecting = 2
            self.selected_label.config(text=f"Player 1 chose {symbol} 🧑‍🦱\nPlayer 2, pick your symbol")
            for btn in self.symbol_buttons:
                if btn['text'] == symbol:
                    btn.config(state="disabled", bg="#666")
        elif self.turn_selecting == 2 and symbol != self.player1_symbol:
            self.player2_symbol = symbol
            self.selected_label.config(text=f"Player 1: {self.player1_symbol} | Player 2: {self.player2_symbol}")
            for btn in self.symbol_buttons:
                if btn['text'] == symbol:
                    btn.config(state="disabled", bg="#666")
            self.start_btn.config(state="normal")

    # ------------------- Start Game -------------------
    def start_game(self):
        self.clear_screen()
        self.board = [""] * 9
        self.turn = self.player1_symbol
        self.mode = getattr(self, "mode", "vs_friend")

        self.status_label = tk.Label(
            self.root,
            text=f"Turn: {self.turn} | Mode: {getattr(self, 'difficulty', 'Hard').title()}",
            font=("Helvetica", 20, "bold"),
            bg="#000000", fg="white"
        )

        self.status_label.pack(pady=30)

        frame = tk.Frame(self.root, bg="#000000")
        frame.pack()

        self.buttons = []
        for i in range(9):
            btn = tk.Button(frame, text="", font=("Arial", 36), width=4, height=2,
                            bg="#cfe9ba", fg="#333", relief="raised",
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i // 3, column=i % 3, padx=10, pady=10)
            self.buttons.append(btn)

        # Hide restart & back buttons initially
        self.restart_button.place_forget()
        self.back_button.place_forget()

    # ------------------- Handle Click -------------------
    def on_click(self, index):
        if self.board[index] == "" and self.check_winner() is None:
            self.make_move(index, self.turn)

            if self.mode == "vs_computer" and self.turn == self.player2_symbol:
                self.status_label.config(text="Computer is thinking...")
                self.root.after(500, self.computer_move)

    # ------------------- Make Move -------------------
    def make_move(self, index, symbol):
        self.board[index] = symbol
        self.buttons[index].config(text=symbol, state="disabled",
                                   disabledforeground="#ff5722" if symbol == self.player1_symbol else "#3f51b5")

        winner = self.check_winner()
        if winner:
            result = "It's a draw!" if winner == "Draw" else f"{winner} wins!"
            self.status_label.config(text=result)

            # Disable all buttons
            for b in self.buttons:
                b.config(state="disabled")

            # Show restart and back buttons
            self.restart_button.place(relx=0.3, rely=0.9, anchor="center")
            self.back_button.place(relx=0.7, rely=0.9, anchor="center")
            return

        # Switch turn
        self.turn = self.player2_symbol if symbol == self.player1_symbol else self.player1_symbol
        self.status_label.config(text=f"Turn: {self.turn}")

    # ------------------- Unbeatable AI -------------------
    import random

    def computer_move(self):
        available_moves = [i for i in range(9) if self.board[i] == ""]

        if self.difficulty == "easy":
            # Random move — you can easily win here
            best_move = random.choice(available_moves)

        elif self.difficulty == "medium":
            # 50% chance random, 50% minimax
            if random.random() < 0.5:
                best_move = random.choice(available_moves)
            else:
                best_score = -float('inf')
                best_move = None
                for i in range(9):
                    if self.board[i] == "":
                        self.board[i] = self.player2_symbol
                        score = self.minimax(self.board, 0, False)
                        self.board[i] = ""
                        if score > best_score:
                            best_score = score
                            best_move = i

        else:  # hard mode — perfect AI
            best_score = -float('inf')
            best_move = None
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = self.player2_symbol
                    score = self.minimax(self.board, 0, False)
                    self.board[i] = ""
                    if score > best_score:
                        best_score = score
                        best_move = i

        # Execute the chosen move
        if best_move is not None:
            self.make_move(best_move, self.player2_symbol)

    def minimax(self, board, depth, is_maximizing):
        winner = self.check_winner_board(board)
        if winner == self.player2_symbol:
            return 1
        elif winner == self.player1_symbol:
            return -1
        elif winner == "Draw":
            return 0

        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if board[i] == "":
                    board[i] = self.player2_symbol
                    score = self.minimax(board, depth + 1, False)
                    board[i] = ""
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if board[i] == "":
                    board[i] = self.player1_symbol
                    score = self.minimax(board, depth + 1, True)
                    board[i] = ""
                    best_score = min(score, best_score)
            return best_score

    # ------------------- Check Winner -------------------
    def check_winner_board(self, board):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in winning_combinations:
            if board[a] == board[b] == board[c] != "":
                return board[a]
        if all(cell != "" for cell in board):
            return "Draw"
        return None

    def check_winner(self):
        return self.check_winner_board(self.board)

    # ------------------- Restart Game -------------------
    def restart_game(self):
        for button in getattr(self, "buttons", []):
            button.config(text="", state="normal", bg="#cfe9ba")
        self.board = [""] * 9
        self.turn = getattr(self, "player1_symbol", "❌")
        self.status_label.config(text=f"Turn: {self.turn}")

        # Hide restart and back buttons
        self.restart_button.place_forget()
        self.back_button.place_forget()

    # ------------------- Clear Screen -------------------
    def clear_screen(self):
        for widget in self.root.winfo_children():
            if widget not in [self.restart_button, self.back_button]:
                widget.destroy()

    # ------------------- Start vs Computer -------------------
    def start_vs_computer(self):
        self.mode = "vs_computer"

        # Difficulty level selection
        difficulty = simpledialog.askstring(
            "Difficulty",
            "Choose difficulty: Easy / Medium / Hard",
            parent=self.root
        )
        if difficulty:
            self.difficulty = difficulty.strip().lower()
        else:
            self.difficulty = "hard"  # default

        self.player1_name = simpledialog.askstring("Player", "Enter your name:", parent=self.root)
        self.player2_name = "Computer"
        self.player1_symbol = simpledialog.askstring("Symbol", f"{self.player1_name}, choose your emoji (e.g., 🐱):",
                                                     parent=self.root)
        self.player2_symbol = "🤖"
        self.start_game()


# ------------------- Run App -------------------
root = tk.Tk()
app = FancyTicTacToe(root)
root.mainloop()
