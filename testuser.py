import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('databases/database.db')
cursor = conn.cursor()


hashed_pw = generate_password_hash('testWachtwoord', method='pbkdf2:sha256')
cursor.execute("INSERT INTO userspage (login, password, display_name, is_admin) VALUES (?, ?, ?, ?)",
               ('test@example.com', hashed_pw, 'Test User', 0))
conn.commit()
conn.close()