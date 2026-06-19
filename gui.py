import customtkinter as ctk
from player import Player
from game_engine import CryptoChallenge, PhishingDetection, BruteForceDefense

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
        
        usernames = self.db.get_all_usernames()
        if not usernames:
            usernames = ["No accounts found"]
        
        self.username_dropdown = ctk.CTkOptionMenu(frame, values=usernames, width=250)
        self.username_dropdown.pack(pady=10)
        
        self.password_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=250)
        self.password_entry.pack(pady=10)
        
        self.msg_label = ctk.CTkLabel(frame, text="", text_color="red")
        self.msg_label.pack(pady=5)
        
        login_btn = ctk.CTkButton(frame, text="Log In", command=self.login, width=250, fg_color="#00AA88", hover_color="#008866")
        login_btn.pack(pady=10)
        
        create_btn = ctk.CTkButton(frame, text="Create New Account", command=self.show_register_screen, width=250)
        create_btn.pack(pady=10)

    def show_register_screen(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=50, padx=50, fill="both", expand=True)
        
        title = ctk.CTkLabel(frame, text="REGISTER NEW ACCOUNT", font=("Courier", 24, "bold"), text_color="#00FFCC")
        title.pack(pady=40)
        
        self.new_user_entry = ctk.CTkEntry(frame, placeholder_text="Username", width=250)
        self.new_user_entry.pack(pady=10)
        
        self.new_pass_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=250)
        self.new_pass_entry.pack(pady=10)
        
        self.reg_msg_label = ctk.CTkLabel(frame, text="", text_color="red")
        self.reg_msg_label.pack(pady=5)
        
        create_btn = ctk.CTkButton(frame, text="Create Account", command=self.create_account, width=250, fg_color="#00AA88", hover_color="#008866")
        create_btn.pack(pady=10)
        
        back_btn = ctk.CTkButton(frame, text="Back to Login", command=self.show_login_screen, width=250, fg_color="transparent", border_width=1)
        back_btn.pack(pady=10)
        
    def login(self):
        username = self.username_dropdown.get()
        if username == "No accounts found":
            self.msg_label.configure(text="No accounts to log into. Please register.", text_color="red")
            return
            
        password = self.password_entry.get().strip()
        if not password:
            self.msg_label.configure(text="Please fill password field", text_color="red")
            return
            
        success, msg = self.db.verify_login(username, password)
        if success:
            data = self.db.get_player_data(username)
            if data:
                self.player = Player(username, data['level'], data['sub_level'], data['lives'], data.get('donuts', 0))
                
                # Check if it's a fresh account (Level 1, Sub-level 1)
                if self.player.level == 1 and self.player.sub_level == 1:
                    self.show_intro_screen_1()
                else:
                    self.show_dashboard()
            else:
                self.msg_label.configure(text="Error loading player data", text_color="red")
        else:
            self.msg_label.configure(text=msg, text_color="red")
            
    def create_account(self):
        username = self.new_user_entry.get().strip()
        password = self.new_pass_entry.get().strip()
        
        if not username or not password:
            self.reg_msg_label.configure(text="Please fill all fields", text_color="red")
            return
            
        success, msg = self.db.create_account(username, password)
        if success:
            self.show_login_screen()
            self.msg_label.configure(text="Account created! Please log in.", text_color="green")
        else:
            self.reg_msg_label.configure(text=msg, text_color="red")

    def show_intro_screen_1(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="CRITICAL ALERT", font=("Courier", 32, "bold"), text_color="red").pack(pady=40)
        
        intro_text = (
            "Your account has been HACKED.\n\n"
            "If you die, your account gets deleted permanently.\n"
            "You must complete security missions to survive."
        )
        
        ctk.CTkLabel(frame, text=intro_text, font=("Courier", 18), justify="center").pack(pady=30)
        
        ctk.CTkButton(frame, text="NEXT", command=self.show_intro_screen_2, fg_color="red", hover_color="darkred", font=("Courier", 18, "bold"), height=50).pack(pady=50)

    def show_intro_screen_2(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(frame, text="SYSTEM PROTOCOLS", font=("Courier", 32, "bold"), text_color="#00FFCC").pack(pady=40)
        
        intro_text = (
            "• You start with 5 lives (♥).\n"
            "• If you fail a mission, you lose 1 life.\n"
            "• If you lose all lives, your account is wiped from the database.\n\n"
            "• Every mission you successfully clear rewards you with 1 Donut (🍩).\n"
            "• Collect 3 Donuts to refill 1 life.\n"
            "• You cannot exceed 5 lives at any time."
        )
        
        ctk.CTkLabel(frame, text=intro_text, font=("Courier", 18), justify="left").pack(pady=30)
        
        ctk.CTkButton(frame, text="I UNDERSTAND", command=self.show_dashboard, fg_color="#00AA88", hover_color="#008866", font=("Courier", 18, "bold"), height=50).pack(pady=50)

    def show_dashboard(self):
        self.clear_container()
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        header = ctk.CTkLabel(frame, text=f"OPERATOR: {self.player.username.upper()}", font=("Courier", 24, "bold"), text_color="#00FFCC")
        header.pack(pady=20)
        
        stats_frame = ctk.CTkFrame(frame)
        stats_frame.pack(pady=20, fill="x", padx=50)
        
        ctk.CTkLabel(stats_frame, text=f"Level: {self.player.level}", font=("Arial", 18)).pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(stats_frame, text=f"Sub-level: {self.player.sub_level}", font=("Arial", 18)).pack(side="left", padx=10, pady=10)
        
        ctk.CTkLabel(stats_frame, text=f"Donuts: {self.player.donuts} 🍩", font=("Arial", 18), text_color="orange").pack(side="right", padx=10, pady=10)
        ctk.CTkLabel(stats_frame, text=f"Lives: {'♥' * self.player.lives}", font=("Arial", 18), text_color="#FF3366").pack(side="right", padx=10, pady=10)
        
        if self.player.donuts >= 3 and self.player.lives < 5:
            def buy_life():
                if self.player.use_donuts_for_life():
                    self.db.update_player_progress(self.player.username, self.player.level, self.player.sub_level, self.player.lives, self.player.donuts)
                    self.show_dashboard()
            buy_btn = ctk.CTkButton(frame, text="Refill Life (3 🍩)", command=buy_life, fg_color="orange", hover_color="#cc8400", text_color="black")
            buy_btn.pack(pady=5)
        
        game_info = self.get_current_minigame_info()
        
        info_label = ctk.CTkLabel(frame, text=f"NEXT MISSION: {game_info['name']}", font=("Courier", 20))
        info_label.pack(pady=20)
        
        desc_label = ctk.CTkLabel(frame, text=game_info['desc'], font=("Arial", 14), wraplength=500)
        desc_label.pack(pady=10)
        
        start_btn = ctk.CTkButton(frame, text="INITIATE PROTOCOL", command=game_info['cmd'], font=("Courier", 16, "bold"), fg_color="#00AA88", hover_color="#008866", height=50)
        start_btn.pack(pady=30)
        
        logout_btn = ctk.CTkButton(frame, text="Disconnect", command=self.show_login_screen, fg_color="transparent", border_width=1, text_color=("gray10", "#DCE4EE"))
        logout_btn.pack(side="bottom", pady=20)

    def show_result_screen(self, won):
        self.clear_container()
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        if self.player.is_game_over():
            ctk.CTkLabel(frame, text="SYSTEM FAILURE", font=("Courier", 40, "bold"), text_color="red").pack(pady=40)
            ctk.CTkLabel(frame, text="All lives lost.\nYour account has been purged from the database.", font=("Courier", 18)).pack(pady=20)
            
            self.db.delete_account(self.player.username)
            
            btn = ctk.CTkButton(frame, text="Proceed", command=self.show_login_screen, height=50, width=200)
            btn.pack(pady=40)
        else:
            if won:
                ctk.CTkLabel(frame, text="SUCCESS", font=("Courier", 40, "bold"), text_color="green").pack(pady=40)
                ctk.CTkLabel(frame, text="You bypassed the security measure.\n+1 Donut (🍩) earned!", font=("Courier", 18)).pack(pady=20)
            else:
                ctk.CTkLabel(frame, text="LOST", font=("Courier", 40, "bold"), text_color="red").pack(pady=40)
                ctk.CTkLabel(frame, text=f"Mission failed.\nLives remaining: {'♥' * self.player.lives}", font=("Courier", 18)).pack(pady=20)
                
            btn = ctk.CTkButton(frame, text="Proceed", command=self.show_dashboard, height=50, width=200)
            btn.pack(pady=40)

    def update_and_check_state(self, won):
        if won:
            self.player.advance_level()
            self.player.add_donut()
            self.db.update_player_progress(self.player.username, self.player.level, self.player.sub_level, self.player.lives, self.player.donuts)
            self.show_result_screen(True)
        else:
            self.player.lose_life()
            self.db.update_player_progress(self.player.username, self.player.level, self.player.sub_level, self.player.lives, self.player.donuts)
            self.show_result_screen(False)

    def show_tooltip(self, parent_frame, text):
        popup = ctk.CTkToplevel(self)
        popup.title("Info")
        popup.geometry("400x200")
        popup.transient(self) # Keep on top of main window
        popup.grab_set() # Modal
        
        lbl = ctk.CTkLabel(popup, text=text, font=("Courier", 14), wraplength=350)
        lbl.pack(pady=30, padx=20)
        
        btn = ctk.CTkButton(popup, text="Understood", command=popup.destroy)
        btn.pack(pady=10)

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
        
        top_bar = ctk.CTkFrame(frame, fg_color="transparent")
        top_bar.pack(fill="x", padx=10, pady=10)
        
        info_text = "The word has been shifted forward in the alphabet by the given number.\n\nTo decrypt, shift each letter BACKWARDS by that amount. E.g. If the shift is +1, 'B' becomes 'A'."
        ctk.CTkButton(top_bar, text="ⓘ", width=30, height=30, corner_radius=15, command=lambda: self.show_tooltip(frame, info_text)).pack(side="right")
        
        ctk.CTkLabel(frame, text="CRYPTOGRAPHY CHALLENGE", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=0)
        ctk.CTkLabel(frame, text=f"Intercepted Data: {game.scrambled}", font=("Courier", 20)).pack(pady=20)
        ctk.CTkLabel(frame, text=f"Encryption Shift: +{game.shift}", font=("Courier", 16)).pack(pady=10)
        
        answer_entry = ctk.CTkEntry(frame, placeholder_text="Enter decrypted keyword", width=300)
        answer_entry.pack(pady=30)
        
        def submit():
            won = game.check_answer(answer_entry.get())
            self.update_and_check_state(won)
            
        ctk.CTkButton(frame, text="Submit", command=submit).pack(pady=10)
        ctk.CTkButton(frame, text="Abort", command=lambda: self.update_and_check_state(False), fg_color="red", hover_color="darkred").pack(pady=10)

    def play_phishing(self):
        self.clear_container()
        game = PhishingDetection(self.player.level)
        
        frame = ctk.CTkFrame(self.container)
        frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        top_bar = ctk.CTkFrame(frame, fg_color="transparent")
        top_bar.pack(fill="x", padx=10, pady=10)
        
        info_text = "Check the sender's email address closely. If it has weird domains (like .net instead of .com or typos like paypal-security), or asks for urgent password resets via a link, it is phishing!"
        ctk.CTkButton(top_bar, text="ⓘ", width=30, height=30, corner_radius=15, command=lambda: self.show_tooltip(frame, info_text)).pack(side="right")
        
        ctk.CTkLabel(frame, text="PHISHING DETECTION", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=0)
        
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
        
        top_bar = ctk.CTkFrame(frame, fg_color="transparent")
        top_bar.pack(fill="x", padx=10, pady=10)
        
        info_text = "Enter a port number to guess. The system will reply:\n\n- Very Hot: Less than 3 away\n- Hot: Less than 5 away\n- Warm: Less than 7 away\n- Cold: Less than 10 away\n- Very Cold: 10 or more away"
        ctk.CTkButton(top_bar, text="ⓘ", width=30, height=30, corner_radius=15, command=lambda: self.show_tooltip(frame, info_text)).pack(side="right")
        
        ctk.CTkLabel(frame, text="BRUTE FORCE DEFENSE", font=("Courier", 24, "bold"), text_color="#00FFCC").pack(pady=0)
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
                
                # Choose color based on proximity
                color = "orange"
                if res == "Very Hot": color = "#FF3333"
                elif res == "Hot": color = "#FF6600"
                elif res == "Warm": color = "#FFCC00"
                elif res == "Cold": color = "#33CCFF"
                else: color = "#3366FF"
                
                msg_label.configure(text=res, text_color=color)
                guess_entry.delete(0, 'end')
                
                if game.is_game_over():
                    self.update_and_check_state(False)
                    
        ctk.CTkButton(frame, text="Guess", command=submit).pack(pady=10)
        ctk.CTkButton(frame, text="Abort", command=lambda: self.update_and_check_state(False), fg_color="red", hover_color="darkred").pack(pady=10)
