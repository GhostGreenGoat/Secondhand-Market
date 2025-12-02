"""
Seed database with mock data for demo purposes
"""
from database import get_db_connection
from datetime import datetime, timedelta
import random

def seed_campus_locations():
    """Seed campus locations"""
    locations = [
        ("Main Campus", "Library Building", -73.9626, 40.8075),
        ("Main Campus", "Student Center", -73.9636, 40.8085),
        ("Main Campus", "Engineering Hall", -73.9646, 40.8065),
        ("East Campus", "Dormitory A", -73.9556, 40.8095),
        ("East Campus", "Dormitory B", -73.9566, 40.8105),
        ("West Campus", "Sports Complex", -73.9726, 40.8055),
        ("West Campus", "Arts Building", -73.9736, 40.8045),
        ("North Campus", "Medical School", -73.9616, 40.8155),
    ]
    
    conn = get_db_connection()
    for campus, building, long, lat in locations:
        conn.execute('''
            INSERT INTO campus_locations (campus_name, building_name, longitude, latitude)
            VALUES (?, ?, ?, ?)
        ''', (campus, building, long, lat))
    conn.commit()
    conn.close()
    print("✅ Seeded 8 campus locations")

def seed_users():
    """Seed users"""
    users = [
        ("alice_wang", "pass123", "alice.wang@university.edu", "555-0101", "2021001", "Columbia University", "Computer Science", 1),
        ("bob_chen", "pass123", "bob.chen@university.edu", "555-0102", "2021002", "Columbia University", "Business Administration", 2),
        ("carol_li", "pass123", "carol.li@university.edu", "555-0103", "2020003", "Columbia University", "Psychology", 3),
        ("david_zhang", "pass123", "david.zhang@university.edu", "555-0104", "2022004", "Columbia University", "Engineering", 4),
        ("emma_liu", "pass123", "emma.liu@university.edu", "555-0105", "2021005", "Columbia University", "Biology", 5),
        ("frank_wu", "pass123", "frank.wu@university.edu", "555-0106", "2020006", "Columbia University", "Economics", 1),
        ("grace_xu", "pass123", "grace.xu@university.edu", "555-0107", "2022007", "Columbia University", "Art History", 6),
        ("henry_yang", "pass123", "henry.yang@university.edu", "555-0108", "2021008", "Columbia University", "Mathematics", 2),
        ("iris_zhou", "pass123", "iris.zhou@university.edu", "555-0109", "2020009", "Columbia University", "Chemistry", 7),
        ("jack_lin", "pass123", "jack.lin@university.edu", "555-0110", "2022010", "Columbia University", "Political Science", 3),
    ]
    
    conn = get_db_connection()
    for username, pwd, email, phone, student_id, school, major, loc_id in users:
        conn.execute('''
            INSERT INTO users (username, password_hash, email, phone, student_id, 
                             school, major, location_id, rating, total_sales)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (username, pwd, email, phone, student_id, school, major, loc_id, 
              round(random.uniform(4.0, 5.0), 2), random.randint(0, 15)))
    conn.commit()
    conn.close()
    print("✅ Seeded 10 users")

def seed_addresses():
    """Seed addresses"""
    addresses = [
        (1, 1, "Room 301, Building A, East Campus", 1),
        (2, 2, "Room 205, Building B, Main Campus", 1),
        (3, 3, "Apartment 12, Off-campus Housing", 0),
        (4, 4, "Room 401, Dormitory A", 1),
        (5, 5, "Room 102, Building C", 1),
    ]
    
    conn = get_db_connection()
    for user_id, loc_id, address, is_default in addresses:
        conn.execute('''
            INSERT INTO addresses (user_id, location_id, address_line, is_default)
            VALUES (?, ?, ?, ?)
        ''', (user_id, loc_id, address, is_default))
    conn.commit()
    conn.close()
    print("✅ Seeded 5 addresses")

def seed_items_and_listings():
    """Seed physical items and sale listings"""
    items_data = [
        # (item_name, brand, model, category, condition, description, owner_id, original_price, 
        #  title, asking_price, min_price, listing_type, meetup_location, images)
        ("Calculus Textbook 8th Edition", "Pearson", "978-0134766997", "Books", "like_new", 
         "Barely used calculus textbook. Only used for one semester. All pages intact, no markings.", 
         1, 180.00, "Calculus Textbook - Like New!", 60.00, 50.00, "negotiable", "Library Entrance",
         ["https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400"]),
        
        ("MacBook Pro 13 inch", "Apple", "2020 M1", "Electronics", "good",
         "MacBook Pro 13 inch with M1 chip. 8GB RAM, 256GB SSD. Battery health 85%. Minor scratches on the bottom.",
         2, 1299.00, "MacBook Pro M1 - Great Condition", 750.00, 650.00, "negotiable", "Student Center Lobby",
         ["https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400", 
          "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=400"]),
        
        ("IKEA Desk Lamp", "IKEA", "TERTIAL", "Furniture", "good",
         "White desk lamp, perfect for studying. Works perfectly. Moving out sale!",
         3, 25.00, "Desk Lamp - Perfect for Dorm", 10.00, 5.00, "fixed", "East Campus Dormitory",
         ["https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400"]),
        
        ("iPhone 12 Pro", "Apple", "128GB", "Electronics", "good",
         "iPhone 12 Pro in Pacific Blue. 128GB storage. Battery health 88%. Comes with original box and charger.",
         4, 999.00, "iPhone 12 Pro - Pacific Blue", 450.00, 400.00, "auction", "Engineering Hall",
         ["https://images.unsplash.com/photo-1603921326210-6edd2d60ca68?w=400"]),
        
        ("Organic Chemistry Lab Coat", "Generic", "Size M", "Clothing", "like_new",
         "White lab coat, size M. Only used for one semester. Freshly cleaned.",
         5, 35.00, "Lab Coat Size M - Barely Used", 15.00, 10.00, "negotiable", "Medical School Building",
         ["https://images.unsplash.com/photo-1582719471384-894fbb16e074?w=400"]),
        
        ("Gaming Mouse Logitech G502", "Logitech", "G502 HERO", "Electronics", "like_new",
         "High-performance gaming mouse. All buttons work perfectly. Includes original packaging.",
         6, 79.99, "Logitech Gaming Mouse - Like New", 35.00, 30.00, "negotiable", "West Campus Sports Complex",
         ["https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400"]),
        
        ("Bicycle Mountain Bike", "Trek", "Marlin 5", "Sports", "good",
         "21-speed mountain bike. Great for campus commuting. Some wear and tear but fully functional.",
         7, 550.00, "Mountain Bike - Great for Campus!", 200.00, 150.00, "negotiable", "Arts Building Parking",
         ["https://images.unsplash.com/photo-1576435728678-68d0fbf94e91?w=400"]),
        
        ("Microwave Oven", "Panasonic", "NN-SN65K", "Appliances", "good",
         "1200W microwave oven. Works perfectly. Graduating soon, need to sell.",
         1, 120.00, "Microwave - Graduation Sale", 50.00, 40.00, "fixed", "Main Campus Student Center",
         ["https://images.unsplash.com/photo-1585659722983-3a675dabf23d?w=400"]),
        
        ("Yoga Mat with Bag", "Manduka", "PRO", "Sports", "like_new",
         "Premium yoga mat with carrying bag. Barely used. Thick and comfortable.",
         8, 120.00, "Premium Yoga Mat - Almost New", 45.00, 35.00, "negotiable", "Sports Complex",
         ["https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400"]),
        
        ("Python Programming Books Set", "O'Reilly", "Various", "Books", "good",
         "Set of 3 Python programming books: Learning Python, Python Cookbook, Fluent Python. Great for CS students!",
         9, 150.00, "Python Programming Books Bundle", 60.00, 50.00, "negotiable", "Library Building",
         ["https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400"]),
        
        ("Mini Fridge", "Frigidaire", "EFR376", "Appliances", "good",
         "Compact fridge perfect for dorm room. 3.2 cubic feet. Works great, minor dents on sides.",
         10, 150.00, "Mini Fridge - Perfect for Dorm", 70.00, 60.00, "fixed", "Dormitory A Entrance",
         ["https://images.unsplash.com/photo-1571175443880-49e1d25b2bc5?w=400"]),
        
        ("Electric Kettle", "Hamilton Beach", "40880", "Appliances", "like_new",
         "1.7L electric kettle. Boils water in 5 minutes. Barely used, like new condition.",
         2, 30.00, "Electric Kettle - Quick Boil", 15.00, 10.00, "fixed", "Student Center",
         ["https://images.unsplash.com/photo-1563045375-50a6e5701f1e?w=400"]),
        
        ("Scientific Calculator", "Texas Instruments", "TI-84 Plus", "Electronics", "good",
         "TI-84 Plus graphing calculator. Perfect for math and engineering courses. All functions work.",
         3, 120.00, "TI-84 Calculator - Great for Math", 50.00, 40.00, "negotiable", "Engineering Hall",
         ["https://images.unsplash.com/photo-1611329532992-0f73b6b32e1c?w=400"]),
        
        ("Office Chair Ergonomic", "Herman Miller", "Aeron Clone", "Furniture", "good",
         "Comfortable ergonomic office chair. Adjustable height and armrests. Great for long study sessions.",
         4, 200.00, "Ergonomic Office Chair - Comfy!", 80.00, 60.00, "negotiable", "West Campus",
         ["https://images.unsplash.com/photo-1580480055273-228ff5388ef8?w=400"]),
        
        ("Winter Coat North Face", "The North Face", "McMurdo Parka", "Clothing", "like_new",
         "Men's size L winter parka. Warm and waterproof. Only worn a few times.",
         5, 300.00, "North Face Winter Coat - Size L", 120.00, 100.00, "negotiable", "Main Campus",
         ["https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=400"]),
    ]
    
    conn = get_db_connection()
    
    for item_data in items_data:
        (item_name, brand, model, category, condition, description, owner_id, original_price,
         title, asking_price, min_price, listing_type, meetup_location, images) = item_data
        
        # Create physical item
        cursor = conn.execute('''
            INSERT INTO physical_items (item_name, brand, model, category, item_condition, 
                                       description, owner_id, original_price)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (item_name, brand, model, category, condition, description, owner_id, original_price))
        
        item_id = cursor.lastrowid
        
        # Create sale listing
        cursor = conn.execute('''
            INSERT INTO sale_listings (item_id, seller_id, title, asking_price, min_price,
                                      listing_type, meetup_location, is_negotiable, views_count, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (item_id, owner_id, title, asking_price, min_price, listing_type, 
              meetup_location, 1, random.randint(5, 50), 'active'))
        
        listing_id = cursor.lastrowid
        
        # Add images
        for idx, image_url in enumerate(images):
            conn.execute('''
                INSERT INTO item_images (item_id, image_url, is_primary, display_order)
                VALUES (?, ?, ?, ?)
            ''', (item_id, image_url, 1 if idx == 0 else 0, idx))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(items_data)} items with listings and images")

def seed_bids():
    """Seed some bids"""
    bids = [
        (2, 3, 700.00, "Interested! Can we meet tomorrow?", "pending"),
        (2, 4, 720.00, "I can pick it up today if you accept this offer", "pending"),
        (4, 6, 420.00, "Is the price negotiable? Battery health is a bit low", "pending"),
        (7, 8, 180.00, "Can you include a lock?", "accepted"),
        (10, 1, 55.00, "Great deal! I'll take all three books", "accepted"),
        (14, 9, 70.00, "Does it include delivery?", "pending"),
    ]
    
    conn = get_db_connection()
    for listing_id, bidder_id, amount, message, status in bids:
        conn.execute('''
            INSERT INTO bids (listing_id, bidder_id, bid_amount, message, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (listing_id, bidder_id, amount, message, status))
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(bids)} bids")

def seed_orders_and_payments():
    """Seed orders and payments for completed transactions"""
    orders = [
        # (listing_id, buyer_id, seller_id, final_price, status, meetup_location)
        (7, 8, 7, 180.00, "completed", "Arts Building Parking"),
        (10, 1, 9, 55.00, "completed", "Library Building"),
        (3, 5, 3, 10.00, "completed", "East Campus Dormitory"),
    ]
    
    conn = get_db_connection()
    
    for listing_id, buyer_id, seller_id, final_price, status, meetup_loc in orders:
        # Create order
        cursor = conn.execute('''
            INSERT INTO orders (listing_id, buyer_id, seller_id, final_price, 
                              order_status, meetup_location)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (listing_id, buyer_id, seller_id, final_price, status, meetup_loc))
        
        order_id = cursor.lastrowid
        
        # Create payment
        conn.execute('''
            INSERT INTO payments (order_id, payer_id, payment_amount, payment_method, 
                                payment_status, payment_time)
            VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        ''', (order_id, buyer_id, final_price, random.choice(['wechat', 'alipay', 'cash']), 'completed'))
        
        # Update listing status for completed orders
        if status == "completed":
            conn.execute('UPDATE sale_listings SET status = ? WHERE listing_id = ?', ('sold', listing_id))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(orders)} orders with payments")

def seed_reviews():
    """Seed reviews for completed transactions"""
    reviews = [
        # (order_id, reviewer_id, reviewee_id, rating, comment)
        (1, 8, 7, 5, "Great seller! Bike was exactly as described. Smooth transaction!"),
        (1, 7, 8, 5, "Nice buyer, punctual and friendly!"),
        (2, 1, 9, 5, "Books in excellent condition. Very helpful seller!"),
        (2, 9, 1, 4, "Good buyer, quick payment."),
        (3, 5, 3, 5, "Perfect lamp for studying! Thanks!"),
        (3, 3, 5, 5, "Easy transaction, would sell to again."),
    ]
    
    conn = get_db_connection()
    for order_id, reviewer_id, reviewee_id, rating, comment in reviews:
        conn.execute('''
            INSERT INTO reviews (order_id, reviewer_id, reviewee_id, rating, comment)
            VALUES (?, ?, ?, ?, ?)
        ''', (order_id, reviewer_id, reviewee_id, rating, comment))
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(reviews)} reviews")

def seed_favorites():
    """Seed favorites"""
    favorites = [
        (1, 2), (1, 4), (1, 6),
        (2, 1), (2, 3), (2, 5),
        (3, 2), (3, 4),
        (4, 1), (4, 6),
        (5, 2), (5, 8),
    ]
    
    conn = get_db_connection()
    for user_id, listing_id in favorites:
        conn.execute('INSERT INTO favorites (user_id, listing_id) VALUES (?, ?)', 
                    (user_id, listing_id))
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(favorites)} favorites")

def seed_messages():
    """Seed private messages"""
    messages = [
        (1, 2, 2, "Hi! Is the MacBook still available?"),
        (2, 1, 2, "Yes it is! When would you like to meet?"),
        (1, 2, 2, "How about tomorrow at 2pm at the Student Center?"),
        (3, 4, 4, "Can you send more photos of the iPhone?"),
        (4, 3, 4, "Sure, I'll send them shortly!"),
        (5, 6, 6, "Is the gaming mouse RGB?"),
        (6, 5, 6, "Yes! It has customizable RGB lighting."),
        (7, 8, 7, "Great bike! I'll take it at your asking price."),
        (9, 1, 10, "Are all three Python books included in the bundle?"),
        (1, 9, 10, "Yes! All three books are included."),
    ]
    
    conn = get_db_connection()
    for sender_id, receiver_id, listing_id, text in messages:
        conn.execute('''
            INSERT INTO private_messages (sender_id, receiver_id, listing_id, message_text)
            VALUES (?, ?, ?, ?)
        ''', (sender_id, receiver_id, listing_id, text))
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(messages)} messages")

def seed_reports():
    """Seed some reports"""
    reports = [
        (5, 2, 2, "suspicious_listing", "The price seems too good to be true for this MacBook", "pending"),
        (8, None, 4, "fake_item", "This iPhone looks like it might be counterfeit based on the photos", "investigating"),
    ]
    
    conn = get_db_connection()
    for reporter_id, reported_user_id, listing_id, report_type, description, status in reports:
        conn.execute('''
            INSERT INTO reports (reporter_id, reported_user_id, listing_id, 
                               report_type, description, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (reporter_id, reported_user_id, listing_id, report_type, description, status))
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(reports)} reports")

def seed_all():
    """Seed all data"""
    print("\n🌱 Starting database seeding...\n")
    
    seed_campus_locations()
    seed_users()
    seed_addresses()
    seed_items_and_listings()
    seed_bids()
    seed_orders_and_payments()
    seed_reviews()
    seed_favorites()
    seed_messages()
    seed_reports()
    
    print("\n✅ Database seeding completed successfully!")
    print("🎉 Your Campus Marketplace is ready with demo data!\n")

if __name__ == '__main__':
    seed_all()

