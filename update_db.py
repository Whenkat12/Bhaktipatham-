import sqlite3
import requests
from io import BytesIO

# Connect to the database
conn = sqlite3.connect('bhaktipatham.db')
c = conn.cursor()

# Check if image_data column exists
c.execute("PRAGMA table_info(temples)")
columns = c.fetchall()
column_names = [column[1] for column in columns]

# Check if we need to update the schema
if 'image_data' not in column_names:
    print("Creating image_data column...")
    # Create a new table with the desired schema
    c.execute('''
    CREATE TABLE temples_new (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        location TEXT,
        description TEXT,
        history TEXT,
        image_data BLOB,
        created_at TIMESTAMP
    )
    ''')
    
    # Get all temples data
    c.execute("SELECT id, name, location, description, history, image_url, created_at FROM temples")
    temples = c.fetchall()
    
    # For each temple, try to convert image_url to image_data
    for temple in temples:
        temple_id, name, location, description, history, image_url, created_at = temple
        image_data = None
        
        # Try to download the image if it's a URL
        if image_url and isinstance(image_url, str) and image_url.startswith('http'):
            try:
                print(f"Downloading image for {name} from {image_url}")
                response = requests.get(image_url)
                if response.status_code == 200:
                    image_data = response.content
                    print(f"Successfully downloaded image for {name}")
                else:
                    print(f"Failed to download image for {name}: HTTP {response.status_code}")
            except Exception as e:
                print(f"Error downloading image for {name}: {e}")
        
        # Insert the temple with image_data
        c.execute('''
        INSERT INTO temples_new (id, name, location, description, history, image_data, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (temple_id, name, location, description, history, image_data, created_at))
    
    # Drop the old table
    c.execute("DROP TABLE temples")
    
    # Rename the new table to the original name
    c.execute("ALTER TABLE temples_new RENAME TO temples")
    
    print("Database schema updated successfully!")
else:
    # Check if there are any temples with string image_data
    c.execute("SELECT id, name, image_data FROM temples")
    temples = c.fetchall()
    
    fixed_count = 0
    for temple in temples:
        temple_id, name, image_data = temple
        
        # If image_data is a string, try to convert it to binary
        if image_data and isinstance(image_data, str) and image_data.startswith('http'):
            try:
                print(f"Converting image URL to binary for {name}")
                response = requests.get(image_data)
                if response.status_code == 200:
                    binary_data = response.content
                    c.execute("UPDATE temples SET image_data = ? WHERE id = ?", (binary_data, temple_id))
                    fixed_count += 1
                    print(f"Successfully converted image for {name}")
                else:
                    print(f"Failed to download image for {name}: HTTP {response.status_code}")
            except Exception as e:
                print(f"Error converting image for {name}: {e}")
    
    if fixed_count > 0:
        print(f"Fixed {fixed_count} temple images")
    else:
        print("No image conversions needed")

# Commit changes and close connection
conn.commit()
conn.close()
print("Database update completed")