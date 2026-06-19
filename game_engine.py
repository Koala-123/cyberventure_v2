import random

class CryptoChallenge:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.words = ["SECURE", "ENCRYPT", "HACKER", "FIREWALL", "NETWORK", "SYSTEM", "MALWARE", "PHISHING", "DATABASE", "KEYWORD"]
        self.word = random.choice(self.words)
        self.shift = random.randint(1, 5) * difficulty
        self.scrambled = self.caesar_cipher(self.word, self.shift)

    def caesar_cipher(self, text, shift):
        result = ""
        for char in text:
            if char.isalpha():
                base = ord('A')
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                result += char
        return result

    def check_answer(self, answer):
        return answer.upper().strip() == self.word

class MalwareSweeper:
    def __init__(self, difficulty):
        self.grid_size = 3 + difficulty # 4x4 for level 1, 5x5 for level 2, etc.
        self.num_malware = self.grid_size + difficulty
        self.total_safe = (self.grid_size * self.grid_size) - self.num_malware
        self.safe_found = 0
        
        # 0 = safe, 1 = malware
        self.grid = [0] * (self.grid_size * self.grid_size)
        
        # Place malware
        malware_indices = random.sample(range(len(self.grid)), self.num_malware)
        for i in malware_indices:
            self.grid[i] = 1

    def get_adjacent_malware(self, index):
        row = index // self.grid_size
        col = index % self.grid_size
        count = 0
        for r in range(max(0, row - 1), min(self.grid_size, row + 2)):
            for c in range(max(0, col - 1), min(self.grid_size, col + 2)):
                if r == row and c == col:
                    continue
                neighbor_idx = r * self.grid_size + c
                if self.grid[neighbor_idx] == 1:
                    count += 1
        return count

    def reveal(self, index):
        """Returns (is_safe, adjacent_count) if safe, else (False, -1)."""
        if self.grid[index] == 1:
            return False, -1 # Hit malware!
        self.safe_found += 1
        return True, self.get_adjacent_malware(index)

    def is_won(self):
        return self.safe_found >= self.total_safe


class PhishingDetection:
    def __init__(self, difficulty):
        self.emails = [
            {"from": "admin@paypal-security.com", "subject": "Urgent: Account Locked", "body": "We noticed unusual activity on your account. Click the link to unlock: http://paypal-security.com/login", "is_phishing": True},
            {"from": "hr@yourcompany.com", "subject": "Important: Q3 Policy Update", "body": "Please review the attached PDF regarding the updated work from home policy.", "is_phishing": False},
            {"from": "support@netflix-help.net", "subject": "Payment Failed", "body": "Your last payment was declined. Update your billing details here: http://netflix-help.net/billing", "is_phishing": True},
            {"from": "no-reply@github.com", "subject": "[GitHub] Please verify your email", "body": "To complete your registration, please verify your email address by clicking the link provided.", "is_phishing": False},
            {"from": "it-desk@company-admin.org", "subject": "Password Expiry Notice", "body": "Your password will expire in 24 hours. Reset it here: http://company-admin.org/reset", "is_phishing": True},
            {"from": "billing@aws.amazon.com", "subject": "AWS Invoice Available", "body": "Your invoice for the previous month is now available in the AWS console.", "is_phishing": False}
        ]
        self.email = random.choice(self.emails)

    def check_answer(self, user_thinks_phishing: bool):
        return user_thinks_phishing == self.email["is_phishing"]


class BruteForceDefense:
    def __init__(self, difficulty):
        self.max_number = 10 * difficulty
        self.target_port = random.randint(1, self.max_number)
        self.attempts_left = 5

    def guess(self, number):
        self.attempts_left -= 1
        if number == self.target_port:
            return "correct"
        
        diff = abs(number - self.target_port)
        if diff < 3:
            return "Very Hot"
        elif diff < 5:
            return "Hot"
        elif diff < 7:
            return "Warm"
        elif diff < 10:
            return "Cold"
        else:
            return "Very Cold"

    def is_game_over(self):
        return self.attempts_left <= 0
