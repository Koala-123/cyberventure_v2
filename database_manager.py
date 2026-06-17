import sqlite3
import bcrypt

class DatabaseManager:
    def __init__(self, db_path='CVDB.db'):
        self.db_path = db_path

    def get_connection(self):
        """Connect to the SQLite database."""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            print(f"Error connecting to database: {e}")
            return None

    def setup_database(self):
        """Create the Accounts table if it doesn't exist."""
        conn = self.get_connection()
        if conn:
            try:
                cursor = conn.cursor()
                create_table_query = """
                CREATE TABLE IF NOT EXISTS Accounts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    hashed_password TEXT NOT NULL,
                    level INTEGER DEFAULT 1,
                    sub_level INTEGER DEFAULT 1,
                    lives INTEGER DEFAULT 3
                )
                """
                cursor.execute(create_table_query)
                conn.commit()
                print("Database setup complete.")
            except sqlite3.Error as e:
                print(f"Error creating table: {e}")
            finally:
                conn.close()

    def create_account(self, username, password):
        """Create a new account with hashed password."""
        conn = self.get_connection()
        if not conn:
            return False, "Database connection failed."

        try:
            salt = bcrypt.gensalt()
            hashed = bcrypt.hashpw(password.encode('utf-8'), salt)

            cursor = conn.cursor()
            insert_query = "INSERT INTO Accounts (username, hashed_password) VALUES (?, ?)"
            cursor.execute(insert_query, (username, hashed.decode('utf-8')))
            conn.commit()
            return True, "Account created successfully!"
        except sqlite3.IntegrityError:
            return False, "Username already exists."
        except sqlite3.Error as e:
            return False, f"Database error: {e}"
        finally:
            conn.close()

    def verify_login(self, username, password):
        """Verify login credentials."""
        conn = self.get_connection()
        if not conn:
            return False, "Database connection failed."

        try:
            cursor = conn.cursor()
            select_query = "SELECT hashed_password FROM Accounts WHERE username = ?"
            cursor.execute(select_query, (username,))
            result = cursor.fetchone()

            if result:
                stored_hash = result['hashed_password'].encode('utf-8')
                if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                    return True, "Login successful!"
                else:
                    return False, "Incorrect password."
            else:
                return False, "Username not found."
        except sqlite3.Error as e:
            return False, f"Database error: {e}"
        finally:
            conn.close()

    def get_player_data(self, username):
        """Retrieve player data."""
        conn = self.get_connection()
        if not conn:
            return None

        try:
            cursor = conn.cursor()
            select_query = "SELECT level, sub_level, lives FROM Accounts WHERE username = ?"
            cursor.execute(select_query, (username,))
            result = cursor.fetchone()
            return dict(result) if result else None
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            conn.close()

    def update_player_progress(self, username, level, sub_level, lives):
        """Update player level and lives."""
        conn = self.get_connection()
        if not conn:
            return False

        try:
            cursor = conn.cursor()
            update_query = """
            UPDATE Accounts 
            SET level = ?, sub_level = ?, lives = ? 
            WHERE username = ?
            """
            cursor.execute(update_query, (level, sub_level, lives, username))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False
        finally:
            conn.close()

    def delete_account(self, username):
        """Delete account from database."""
        conn = self.get_connection()
        if not conn:
            return False

        try:
            cursor = conn.cursor()
            delete_query = "DELETE FROM Accounts WHERE username = ?"
            cursor.execute(delete_query, (username,))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False
        finally:
            conn.close()
