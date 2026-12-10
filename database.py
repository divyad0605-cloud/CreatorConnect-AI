import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "creators.db"


def initialize_database():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS creators (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                niche TEXT NOT NULL,
                platform TEXT NOT NULL,
                followers INTEGER,
                engagement REAL,
                price INTEGER
            )
        """)

        creators = [
            (1, "Emma Wilson", "Fitness", "Instagram", 65000, 5.2, 500),
            (2, "Sophia Miller", "Beauty", "TikTok", 120000, 7.1, 800),
            (3, "Olivia Davis", "Lifestyle", "Instagram", 28000, 4.8, 250),
            (4, "James Brown", "Technology", "YouTube", 95000, 6.3, 700),
            (5, "Mia Taylor", "Fashion", "Instagram", 85000, 5.9, 600),
            (6, "Noah Anderson", "Fitness", "TikTok", 45000, 8.2, 350),
            (7, "Isabella Thomas", "Food", "YouTube", 72000, 6.5, 550),
            (8, "Lucas Martin", "Technology", "Instagram", 38000, 4.5, 300),
            (9, "Ava Jackson", "Travel", "Instagram", 150000, 5.7, 1000),
            (10, "Charlotte White", "Beauty", "TikTok", 55000, 7.4, 450)
        ]

        conn.executemany("""
            INSERT OR IGNORE INTO creators
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, creators)


def get_creators():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM creators").fetchall()
        return [dict(row) for row in rows]


if __name__ == "__main__":
    initialize_database()
    print("Database created successfully!")
    print("Total creators:", len(get_creators()))

def initialize_campaigns():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS campaigns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                campaign_name TEXT NOT NULL,
                brand_name TEXT NOT NULL,
                creator_name TEXT NOT NULL,
                budget REAL NOT NULL,
                status TEXT DEFAULT 'Pending',
                start_date TEXT,
                end_date TEXT
            )
        """)
        conn.commit()

def add_campaign(campaign_name, brand_name, creator_name,
                 budget, status, start_date, end_date):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO campaigns (
                campaign_name, brand_name, creator_name,
                budget, status, start_date, end_date
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            campaign_name, brand_name, creator_name,
            budget, status, str(start_date), str(end_date)
        ))
        conn.commit()


def get_campaigns():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM campaigns ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]

def initialize_emails():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS emails (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                creator_name TEXT NOT NULL,
                brand_name TEXT NOT NULL,
                product TEXT NOT NULL,
                tone TEXT NOT NULL,
                email_content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def save_email(creator_name, brand_name, product,
               tone, email_content):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO emails (
                creator_name, brand_name, product,
                tone, email_content
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            creator_name, brand_name, product,
            tone, email_content
        ))
        conn.commit()


def get_emails():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM emails ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]