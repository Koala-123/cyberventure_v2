import customtkinter as ctk
from player import Player
from game_engine import CryptoChallenge, MalwareSweeper, PhishingDetection, BruteForceDefense
from tkinter import messagebox

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class CyberventureApp(ctk.CTk):
    def __init__(self, db_manager):
        super().__init__()
        self.db = db_manager
        self.player = None
        
        self.title("Cyberventure 2.0")
        self.geometry("800x600")
        
        # Container for frames
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)
        
        self.show_login_screen()
        
    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()
            
    def show_login_screen(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=50, padx=50, fill="both", expand=True)
        
        title = ctk.CTkLabel(frame, text="CYBERVENTURE 2.0", font=("Courier", 32, "bold"), text_color="#00FFCC")
        title.pack(pady=40)
        
        self.username_entry = ctk.CTkEntry(frame, placeholder_text="Username", width=250)
        self.username_entry.pack(pady=10)
        
        self.password_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=250)
        self.password_entry.pack(pady=10)
        
        self.msg_label = ctk.CTkLabel(frame, text="", text_color="red")
        self.msg_label.pack(pady=5)
        
        login_btn = ctk.CTkButton(frame, text="Log In", command=self.login, width=250, fg_color="#00AA88", hover_color="#008866")
        login_btn.pack(pady=10)
        
        create_btn = ctk.CTkButton(frame, text="Create Account", command=self.create_account, width=250)
        create_btn.pack(pady=10)
        
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.msg_label.configure(text="Please fill all fields", text_color="red")
            return
            
        success, msg = self.db.verify_login(username, password)
        if success:
            data = self.db.get_player_data(username)
            if data:
                self.player = Player(username, data['level'], data['sub_level'], data['lives'])
                self.show_dashboard()
            else:
                self.msg_label.configure(text="Error loading player data", text_color="red")
        else:
            self.msg_label.configure(text=msg, text_color="red")
            
    def create_account(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.msg_label.configure(text="Please fill all fields", text_color="red")
            return
            
        success, msg = self.db.create_account(username, password)
        if success:
            self.msg_label.configure(text=msg, text_color="green")
        else:
            self.msg_label.configure(text=msg, text_color="red")

    def show_dashboard(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        header = ctk.CTkLabel(frame, text=f"OPERATOR: {self.player.username.upper()}", font=("Courier", 24, "bold"), text_color="#00FFCC")
        header.pack(pady=20)
        
        stats_frame = ctk.CTkFrame(frame)
        stats_frame.pack(pady=20, fill="x", padx=50)
        
        ctk.CTkLabel(stats_frame, text=f"Level: {self.player.level}", font=("Arial", 18)).pack(side="left", padx=20, pady=10)
        ctk.CTkLabel(stats_frame, text=f"Sub-level: {self.player.sub_level}", font=("Arial", 18)).pack(side="left", padx=20, pady=10)
        ctk.CTkLabel(stats_frame, text=f"Lives: {'♥' * self.player.lives}", font=("Arial", 18), text_color="#FF3366").pack(side="right", padx=20, pady=10)
        
        game_info = self.get_current_minigame_info()
        
        info_label = ctk.CTkLabel(frame, text=f"NEXT MISSION: {game_info['name']}", font=("Courier", 20))
        info_label.pack(pady=30)
        
        desc_label = ctk.CTkLabel(frame, text=game_info['desc'], font=("Arial", 14), wraplength=500)
        desc_label.pack(pady=10)
        
        start_btn = ctk.CTkButton(frame, text="INITIATE PROTOCOL", command=game_info['cmd'], font=("Courier", 16, "bold"), fg_color="#00AA88", hover_color="#008866", height=50)
        start_btn.pack(pady=40)
        
        logout_btn = ctk.CTkButton(frame, text="Disconnect", command=self.show_login_screen, fg_color="transparent", border_width=1, text_color=("gray10", "#DCE4EE"))
        logout_btn.pack(side="bottom", pady=20)

    def update_and_check_state(self, won):
        if won:
            self.player.advance_level()
            self.db.update_player_progress(self.player.username, self.player.level, self.player.sub_level, self.player.lives)
            messagebox.showinfo("MISSION SUCCESS", "You successfully bypassed the security measure.")
            self.show_dashboard()
        else:
            self.player.lose_life()
            self.db.update_player_progress(self.player.username, self.player.level, self.player.sub_level, self.player.lives)
            
            if self.player.is_game_over():
                self.db.delete_account(self.player.username)
                messagebox.showerror("SYSTEM FAILURE", "All lives lost. Your account has been purged from the database.")
                self.show_login_screen()
            else:
                messagebox.showwarning("MISSION FAILED", f"You failed. Lives remaining: {self.player.lives}")
                self.show_dashboard()

    def get_current_minigame_info(self):
        if self.player.sub_level == 1:
            return {"name": "Cryptography Challenge", "desc": "Decrypt the intercepted message to proceed.", "cmd": self.play_crypto}
        elif self.player.sub_level == 2:
            return {"name": "Phishing Detection", "desc": "Analyze the incoming email and determine if it's a threat.", "cmd": self.play_phishing}
        else: # 3
            return {"name": "Brute Force Defense", "desc": "Guess the locked port number before the hacker breaches it.", "cmd": self.play_brute_force}

    def play_crypto(self):
        self.clear_container()
        game = CryptoChallenge(self.player.level)
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="CRYPTOGRAPHY CHALLENGE", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=20)
        ctk.CTkLabel(frame, text=f"Intercepted Data: {game.scrambled}", font=("Courier", 20)).pack(pady=20)
        ctk.CTkLabel(frame, text=f"Encryption Shift: +{game.shift}", font=("Courier", 16)).pack(pady=10)
        
        answer_entry = ctk.CTkEntry(frame, placeholder_text="Enter decrypted keyword", width=300)
        answer_entry.pack(pady=30)
        
        def submit():
            won = game.check_answer(answer_entry.get())
            self.update_and_check_state(won)
            
        ctk.CTkButton(frame, text="Submit", command=submit).pack(pady=10)
        ctk.CTkButton(frame, text="Abort", command=lambda: self.update_and_check_state(False), fg_color="red", hover_color="darkred").pack(pady=10)

    def play_malware(self):
        self.clear_container()
        game = MalwareSweeper(self.player.level)
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="MALWARE SWEEPER", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=10)
        ctk.CTkLabel(frame, text=f"Find {game.total_safe} safe files. Avoid {game.num_malware} malware files.", font=("Arial", 14)).pack(pady=10)
        
        grid_frame = ctk.CTkFrame(frame, fg_color="transparent")
        grid_frame.pack(pady=20, expand=True)
        
        buttons = []
        for i in range(game.grid_size * game.grid_size):
            row = i // game.grid_size
            col = i % game.grid_size
            
            btn = ctk.CTkButton(grid_frame, text="[FILE]", width=60, height=60, fg_color="#333333", hover_color="#555555")
            btn.grid(row=row, column=col, padx=5, pady=5)
            
            def make_cmd(index, button):
                def cmd():
                    safe, adjacent = game.reveal(index)
                    if safe:
                        button.configure(text=str(adjacent) if adjacent > 0 else " ", fg_color="green", state="disabled")
                        if game.is_won():
                            self.update_and_check_state(True)
                    else:
                        button.configure(text="MALWARE", fg_color="red", state="disabled")
                        self.update_and_check_state(False)
                return cmd
                
            btn.configure(command=make_cmd(i, btn))
            buttons.append(btn)
            
        ctk.CTkButton(frame, text="Abort", command=lambda: self.update_and_check_state(False), fg_color="red", hover_color="darkred").pack(pady=20)

    def play_phishing(self):
        self.clear_container()
        game = PhishingDetection(self.player.level)
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="PHISHING DETECTION", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=10)
        
        email_frame = ctk.CTkFrame(frame, fg_color="#222222")
        email_frame.pack(pady=20, padx=50, fill="x")
        
        ctk.CTkLabel(email_frame, text=f"From: {game.email['from']}", font=("Arial", 14, "bold"), anchor="w").pack(fill="x", padx=10, pady=5)
        ctk.CTkLabel(email_frame, text=f"Subject: {game.email['subject']}", font=("Arial", 14, "bold"), anchor="w").pack(fill="x", padx=10, pady=5)
        ctk.CTkLabel(email_frame, text=f"\n{game.email['body']}\n", font=("Arial", 14), anchor="w", wraplength=400).pack(fill="x", padx=10, pady=10)
        
        def choose(is_phishing):
            won = game.check_answer(is_phishing)
            self.update_and_check_state(won)
            
        btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Safe", command=lambda: choose(False), fg_color="green", hover_color="darkgreen").pack(side="left", padx=20)
        ctk.CTkButton(btn_frame, text="Phishing", command=lambda: choose(True), fg_color="red", hover_color="darkred").pack(side="left", padx=20)
        
    def play_brute_force(self):
        self.clear_container()
        game = BruteForceDefense(self.player.level)
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="BRUTE FORCE DEFENSE", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=20)
        ctk.CTkLabel(frame, text=f"Guess the locked port number (1 to {game.max_number})", font=("Courier", 16)).pack(pady=10)
        
        attempts_label = ctk.CTkLabel(frame, text=f"Attempts left: {game.attempts_left}", font=("Courier", 16), text_color="yellow")
        attempts_label.pack(pady=10)
        
        msg_label = ctk.CTkLabel(frame, text="", font=("Courier", 14))
        msg_label.pack(pady=10)
        
        guess_entry = ctk.CTkEntry(frame, placeholder_text="Enter port number", width=200)
        guess_entry.pack(pady=20)
        
        def submit():
            try:
                num = int(guess_entry.get())
            except ValueError:
                msg_label.configure(text="Please enter a valid number.", text_color="red")
                return
                
            res = game.guess(num)
            if res == "correct":
                self.update_and_check_state(True)
            else:
                attempts_label.configure(text=f"Attempts left: {game.attempts_left}")
                msg_label.configure(text=f"Too {res}!", text_color="orange")
                guess_entry.delete(0, 'end')
                
                if game.is_game_over():
                    self.update_and_check_state(False)
                    
        ctk.CTkButton(frame, text="Guess", command=submit).pack(pady=10)
        ctk.CTkButton(frame, text="Abort", command=lambda: self.update_and_check_state(False), fg_color="red", hover_color="darkred").pack(pady=10)
