# Cyberventure 2.0

Cyberventure is an interactive, educational desktop game designed to highlight the importance of cybersecurity. The narrative begins with a critical scenario: your account has been hacked! To save your account from permanent deletion, you must successfully navigate a series of cybersecurity challenges. 

You are granted 3 lives. Failing a challenge costs a life, and losing all lives results in your account being permanently wiped from the database.

## Mini-Games
Cyberventure 2.0 integrates real-world cybersecurity concepts into the following mini-games:
1. **Cryptography Challenge:** Unscramble and decrypt messages using a Caesar cipher. Calculate the shift to decrypt the intercepted data.
2. **Phishing Detection:** Analyze mock emails to spot suspicious sender addresses, malicious links, or fake urgency to determine if an email is safe or a phishing attempt.
3. **Brute Force Defense:** A number-guessing game representing an attempt to lock down a port before a hacker breaches it. 

## Features
- **Sleek UI:** Built with CustomTkinter for a modern, dark-mode, cyberpunk aesthetic.
- **Secure Backend:** Uses SQLite for a lightweight, zero-configuration local database.
- **Password Security:** All player passwords are securely hashed using `bcrypt` before being stored in the database.
- **Difficulty Scaling:** As you progress through the levels, the grid gets larger, ciphers shift further, and port ranges increase.

## Installation & Setup
### Prerequisites
- Python 3.10+
- (Optional but recommended) A virtual environment

### Instructions
1. **Prepare the Directory:**
   Ensure all project files are in the same directory.

2. **Set up a Virtual Environment (Recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *Note: If you are on macOS and run into issues with the GUI rendering, you may need to ensure Python's Tkinter module is installed via your package manager (e.g., `brew install python-tk@3.14`).*

4. **Run the Game:**
   ```bash
   python main.py
   ```
   The database (`CVDB.db`) will automatically initialize itself upon first launch.

## How to Play
1. Launch the application and click **Create Account**.
2. Enter a unique username and password.
3. **Log In** with your new credentials.
4. From the Dashboard, click **INITIATE PROTOCOL** to start your next mission.
5. If you fail a mission, you will lose a life (♥). If you lose all 3 lives, your account will be permanently deleted!
