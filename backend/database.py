"""
Database initialization and schema creation for Campus Marketplace
Based on the ER diagram with 13 core tables
"""
import sqlite3
from datetime import datetime

DATABASE_NAME = 'campus_marketplace.db'

def get_db_connection():
    """Create and return a database connection"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row  # Enable column access by name
    return conn

def init_database():
    """Initialize database with complete schema"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 1. Campus Locations - 校园位置表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS campus_locations (
            location_id INTEGER PRIMARY KEY AUTOINCREMENT,
            campus_name VARCHAR(100) NOT NULL,
            building_name VARCHAR(100),
            longitude DECIMAL(10,7),
            latitude DECIMAL(10,7),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 2. Users - 用户表（核心）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            phone VARCHAR(20),
            avatar_url VARCHAR(255),
            student_id VARCHAR(50),
            school VARCHAR(100),
            major VARCHAR(100),
            location_id INTEGER,
            rating DECIMAL(3,2) DEFAULT 5.0,
            total_sales INTEGER DEFAULT 0,
            status TEXT DEFAULT 'active' CHECK(status IN ('active', 'suspended', 'banned')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (location_id) REFERENCES campus_locations(location_id)
        )
    ''')
    
    # 3. Addresses - 地址表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS addresses (
            address_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            location_id INTEGER,
            address_line VARCHAR(255) NOT NULL,
            is_default BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (location_id) REFERENCES campus_locations(location_id)
        )
    ''')
    
    # 4. Physical Items - 实物商品表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS physical_items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name VARCHAR(200) NOT NULL,
            brand VARCHAR(100),
            model VARCHAR(100),
            category VARCHAR(50) NOT NULL,
            item_condition TEXT DEFAULT 'good' CHECK(item_condition IN ('new', 'like_new', 'good', 'fair', 'poor')),
            description TEXT,
            owner_id INTEGER,
            purchase_date DATE,
            original_price DECIMAL(10,2),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (owner_id) REFERENCES users(user_id)
        )
    ''')
    
    # 5. Sale Listings - 销售列表表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sale_listings (
            listing_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            title VARCHAR(200) NOT NULL,
            asking_price DECIMAL(10,2) NOT NULL,
            min_price DECIMAL(10,2),
            listing_type TEXT DEFAULT 'negotiable' CHECK(listing_type IN ('fixed', 'negotiable', 'auction')),
            status TEXT DEFAULT 'active' CHECK(status IN ('active', 'sold', 'cancelled', 'expired')),
            views_count INTEGER DEFAULT 0,
            meetup_location VARCHAR(255),
            is_negotiable BOOLEAN DEFAULT 1,
            expiry_date TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (item_id) REFERENCES physical_items(item_id) ON DELETE CASCADE,
            FOREIGN KEY (seller_id) REFERENCES users(user_id)
        )
    ''')
    
    # 6. Item Images - 商品图片表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS item_images (
            image_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id INTEGER NOT NULL,
            image_url VARCHAR(255) NOT NULL,
            is_primary BOOLEAN DEFAULT 0,
            display_order INTEGER DEFAULT 0,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (item_id) REFERENCES physical_items(item_id) ON DELETE CASCADE
        )
    ''')
    
    # 7. Bids - 出价/竞价表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bids (
            bid_id INTEGER PRIMARY KEY AUTOINCREMENT,
            listing_id INTEGER NOT NULL,
            bidder_id INTEGER NOT NULL,
            bid_amount DECIMAL(10,2) NOT NULL,
            bid_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            message TEXT,
            status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'accepted', 'rejected', 'withdrawn')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (listing_id) REFERENCES sale_listings(listing_id) ON DELETE CASCADE,
            FOREIGN KEY (bidder_id) REFERENCES users(user_id)
        )
    ''')
    
    # 8. Orders - 订单表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            listing_id INTEGER NOT NULL,
            buyer_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            final_price DECIMAL(10,2) NOT NULL,
            order_status TEXT DEFAULT 'pending' CHECK(order_status IN ('pending', 'confirmed', 'completed', 'cancelled', 'disputed')),
            meetup_time TIMESTAMP,
            meetup_location VARCHAR(255),
            delivery_method TEXT DEFAULT 'meetup' CHECK(delivery_method IN ('meetup', 'campus_delivery', 'express')),
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (listing_id) REFERENCES sale_listings(listing_id),
            FOREIGN KEY (buyer_id) REFERENCES users(user_id),
            FOREIGN KEY (seller_id) REFERENCES users(user_id)
        )
    ''')
    
    # 9. Payments - 支付记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            payer_id INTEGER NOT NULL,
            payment_amount DECIMAL(10,2) NOT NULL,
            payment_method TEXT NOT NULL CHECK(payment_method IN ('wechat', 'alipay', 'cash', 'bank_transfer')),
            transaction_id VARCHAR(100),
            payment_status TEXT DEFAULT 'pending' CHECK(payment_status IN ('pending', 'completed', 'failed', 'refunded')),
            payment_time TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
            FOREIGN KEY (payer_id) REFERENCES users(user_id)
        )
    ''')
    
    # 10. Reviews - 评价表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reviews (
            review_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            reviewer_id INTEGER NOT NULL,
            reviewee_id INTEGER NOT NULL,
            rating INTEGER CHECK(rating >= 1 AND rating <= 5) NOT NULL,
            comment TEXT,
            evidence_url VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
            FOREIGN KEY (reviewer_id) REFERENCES users(user_id),
            FOREIGN KEY (reviewee_id) REFERENCES users(user_id)
        )
    ''')
    
    # 11. Reports - 举报表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            report_id INTEGER PRIMARY KEY AUTOINCREMENT,
            reporter_id INTEGER NOT NULL,
            reported_user_id INTEGER,
            listing_id INTEGER,
            report_type VARCHAR(50) NOT NULL,
            description TEXT NOT NULL,
            evidence_url TEXT,
            status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'investigating', 'resolved', 'dismissed')),
            processed_by INTEGER,
            processed_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (reporter_id) REFERENCES users(user_id),
            FOREIGN KEY (reported_user_id) REFERENCES users(user_id),
            FOREIGN KEY (listing_id) REFERENCES sale_listings(listing_id) ON DELETE SET NULL,
            FOREIGN KEY (processed_by) REFERENCES users(user_id)
        )
    ''')
    
    # 12. Favorites - 收藏表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS favorites (
            favorite_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            listing_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (listing_id) REFERENCES sale_listings(listing_id) ON DELETE CASCADE,
            UNIQUE(user_id, listing_id)
        )
    ''')
    
    # 13. Private Messages - 私信表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS private_messages (
            message_id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_id INTEGER NOT NULL,
            receiver_id INTEGER NOT NULL,
            listing_id INTEGER,
            message_text TEXT NOT NULL,
            is_read BOOLEAN DEFAULT 0,
            sent_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (sender_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (receiver_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (listing_id) REFERENCES sale_listings(listing_id) ON DELETE SET NULL
        )
    ''')
    
    # Create indexes for performance
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_username ON users(username)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_sale_listings_status ON sale_listings(status)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_sale_listings_seller ON sale_listings(seller_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_orders_buyer ON orders(buyer_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_orders_seller ON orders(seller_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_messages_receiver ON private_messages(receiver_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_bids_listing ON bids(listing_id)')
    
    conn.commit()
    conn.close()
    
    print("✅ Database schema created successfully with 13 tables!")

if __name__ == '__main__':
    init_database()

