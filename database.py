import sqlite3

conn = sqlite3.connect("stylesense.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS outfits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gender TEXT,
    occasion TEXT,
    recommendation TEXT
)
""")

data = [
    ("Female", "College", "Kurti with jeans and sneakers"),
    ("Female", "Party", "Stylish dress with heels"),
    ("Female", "Office", "Formal top with trousers"),
    ("Female", "Wedding", "Saree or Lehenga"),
    ("Male", "College", "T-shirt, jeans, sneakers"),
    ("Male", "Party", "Shirt, pants, loafers"),
    ("Male", "Office", "Formal shirt and trousers"),
    ("Male", "Wedding", "Kurta pajama or sherwani")
]

cursor.executemany("INSERT INTO outfits (gender, occasion, recommendation) VALUES (?, ?, ?)", data)

conn.commit()
conn.close()

print("Database created successfully!")
