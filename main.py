from database_manager import DatabaseManager
from gui import CyberventureApp

def main():
    # Initialize DB Manager
    db = DatabaseManager()
    db.setup_database()
    
    # Run the GUI
    app = CyberventureApp(db)
    app.mainloop()

if __name__ == "__main__":
    main()
