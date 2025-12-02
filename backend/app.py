"""
Flask Application for Campus Marketplace
Main entry point with API routes
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
from database import init_database, get_db_connection
from datetime import datetime
import json
import sqlite3

app = Flask(__name__)

# Enable CORS for all origins (development mode)
CORS(app, origins="*", supports_credentials=False)

# Initialize database on startup
init_database()

# ============== Utility Functions ==============
def dict_from_row(row):
    """Convert sqlite3.Row to dictionary"""
    return {key: row[key] for key in row.keys()}

# ============== 1. REGISTRATION MODULE ==============

@app.route('/api/campus-locations', methods=['GET'])
def get_campus_locations():
    """Get all campus locations"""
    conn = get_db_connection()
    locations = conn.execute('SELECT * FROM campus_locations').fetchall()
    conn.close()
    return jsonify([dict_from_row(loc) for loc in locations])

@app.route('/api/users/register', methods=['POST'])
def register_user():
    """Register a new user"""
    data = request.json
    conn = get_db_connection()
    
    try:
        cursor = conn.execute('''
            INSERT INTO users (username, password_hash, email, phone, student_id, 
                             school, major, location_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (data['username'], data['password'], data['email'], 
              data.get('phone'), data.get('student_id'),
              data.get('school'), data.get('major'), data.get('location_id')))
        
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'user_id': user_id, 'message': 'User registered successfully'}), 201
    except sqlite3.IntegrityError as e:
        conn.close()
        return jsonify({'success': False, 'message': 'Username or email already exists'}), 400

@app.route('/api/users/login', methods=['POST'])
def login_user():
    """User login"""
    data = request.json
    conn = get_db_connection()
    
    user = conn.execute('''
        SELECT user_id, username, email, avatar_url, rating, total_sales, school, major
        FROM users 
        WHERE (username = ? OR email = ?) AND password_hash = ? AND status = 'active'
    ''', (data['username'], data['username'], data['password'])).fetchone()
    
    conn.close()
    
    if user:
        return jsonify({'success': True, 'user': dict_from_row(user)})
    else:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user_profile(user_id):
    """Get user profile"""
    conn = get_db_connection()
    user = conn.execute('''
        SELECT u.*, cl.campus_name, cl.building_name
        FROM users u
        LEFT JOIN campus_locations cl ON u.location_id = cl.location_id
        WHERE u.user_id = ?
    ''', (user_id,)).fetchone()
    conn.close()
    
    if user:
        return jsonify(dict_from_row(user))
    return jsonify({'error': 'User not found'}), 404

# ============== 2. ITEM LISTING MODULE ==============

@app.route('/api/listings', methods=['GET'])
def get_listings():
    """Get all active listings with filters"""
    category = request.args.get('category')
    search = request.args.get('search')
    min_price = request.args.get('min_price')
    max_price = request.args.get('max_price')
    
    query = '''
        SELECT sl.*, pi.item_name, pi.category, pi.item_condition, 
               u.username as seller_name, u.rating as seller_rating,
               (SELECT image_url FROM item_images WHERE item_id = pi.item_id AND is_primary = 1 LIMIT 1) as image_url
        FROM sale_listings sl
        JOIN physical_items pi ON sl.item_id = pi.item_id
        JOIN users u ON sl.seller_id = u.user_id
        WHERE sl.status = 'active'
    '''
    params = []
    
    if category:
        query += ' AND pi.category = ?'
        params.append(category)
    
    if search:
        query += ' AND (sl.title LIKE ? OR pi.item_name LIKE ? OR pi.description LIKE ?)'
        search_term = f'%{search}%'
        params.extend([search_term, search_term, search_term])
    
    if min_price:
        query += ' AND sl.asking_price >= ?'
        params.append(min_price)
    
    if max_price:
        query += ' AND sl.asking_price <= ?'
        params.append(max_price)
    
    query += ' ORDER BY sl.created_at DESC'
    
    conn = get_db_connection()
    listings = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify([dict_from_row(listing) for listing in listings])

@app.route('/api/listings/<int:listing_id>', methods=['GET'])
def get_listing_detail(listing_id):
    """Get detailed listing information"""
    conn = get_db_connection()
    
    # Get listing with item and seller info
    listing = conn.execute('''
        SELECT sl.*, pi.*, u.username as seller_name, u.avatar_url as seller_avatar,
               u.rating as seller_rating, u.total_sales as seller_sales, u.phone as seller_phone
        FROM sale_listings sl
        JOIN physical_items pi ON sl.item_id = pi.item_id
        JOIN users u ON sl.seller_id = u.user_id
        WHERE sl.listing_id = ?
    ''', (listing_id,)).fetchone()
    
    if not listing:
        conn.close()
        return jsonify({'error': 'Listing not found'}), 404
    
    # Get all images
    images = conn.execute('''
        SELECT * FROM item_images 
        WHERE item_id = ? 
        ORDER BY display_order
    ''', (listing['item_id'],)).fetchall()
    
    # Get bid history
    bids = conn.execute('''
        SELECT b.*, u.username as bidder_name
        FROM bids b
        JOIN users u ON b.bidder_id = u.user_id
        WHERE b.listing_id = ?
        ORDER BY b.bid_amount DESC, b.bid_time DESC
    ''', (listing_id,)).fetchall()
    
    # Update view count
    conn.execute('UPDATE sale_listings SET views_count = views_count + 1 WHERE listing_id = ?', (listing_id,))
    conn.commit()
    conn.close()
    
    result = dict_from_row(listing)
    result['images'] = [dict_from_row(img) for img in images]
    result['bids'] = [dict_from_row(bid) for bid in bids]
    
    return jsonify(result)

@app.route('/api/listings', methods=['POST'])
def create_listing():
    """Create a new listing"""
    data = request.json
    conn = get_db_connection()
    
    try:
        # Create physical item
        cursor = conn.execute('''
            INSERT INTO physical_items (item_name, brand, model, category, item_condition, 
                                       description, owner_id, purchase_date, original_price)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (data['item_name'], data.get('brand'), data.get('model'), data['category'],
              data.get('item_condition', 'good'), data.get('description'), 
              data['seller_id'], data.get('purchase_date'), data.get('original_price')))
        
        item_id = cursor.lastrowid
        
        # Create sale listing
        cursor = conn.execute('''
            INSERT INTO sale_listings (item_id, seller_id, title, asking_price, min_price,
                                      listing_type, meetup_location, is_negotiable)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (item_id, data['seller_id'], data['title'], data['asking_price'],
              data.get('min_price'), data.get('listing_type', 'negotiable'),
              data.get('meetup_location'), data.get('is_negotiable', 1)))
        
        listing_id = cursor.lastrowid
        
        # Add images if provided
        if 'images' in data and data['images']:
            for idx, image_url in enumerate(data['images']):
                conn.execute('''
                    INSERT INTO item_images (item_id, image_url, is_primary, display_order)
                    VALUES (?, ?, ?, ?)
                ''', (item_id, image_url, 1 if idx == 0 else 0, idx))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'listing_id': listing_id}), 201
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)}), 400

# ============== 3. TRANSACTION MODULE ==============

@app.route('/api/bids', methods=['POST'])
def place_bid():
    """Place a bid on a listing"""
    data = request.json
    conn = get_db_connection()
    
    cursor = conn.execute('''
        INSERT INTO bids (listing_id, bidder_id, bid_amount, message)
        VALUES (?, ?, ?, ?)
    ''', (data['listing_id'], data['bidder_id'], data['bid_amount'], data.get('message')))
    
    bid_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'bid_id': bid_id}), 201

@app.route('/api/bids/<int:bid_id>/accept', methods=['PUT'])
def accept_bid(bid_id):
    """Accept a bid and create an order"""
    conn = get_db_connection()
    
    # Get bid information
    bid = conn.execute('''
        SELECT b.*, sl.seller_id, sl.item_id
        FROM bids b
        JOIN sale_listings sl ON b.listing_id = sl.listing_id
        WHERE b.bid_id = ?
    ''', (bid_id,)).fetchone()
    
    if not bid:
        conn.close()
        return jsonify({'error': 'Bid not found'}), 404
    
    # Update bid status
    conn.execute('UPDATE bids SET status = ? WHERE bid_id = ?', ('accepted', bid_id))
    
    # Create order
    cursor = conn.execute('''
        INSERT INTO orders (listing_id, buyer_id, seller_id, final_price)
        VALUES (?, ?, ?, ?)
    ''', (bid['listing_id'], bid['bidder_id'], bid['seller_id'], bid['bid_amount']))
    
    order_id = cursor.lastrowid
    
    # Update listing status
    conn.execute('UPDATE sale_listings SET status = ? WHERE listing_id = ?', 
                ('sold', bid['listing_id']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'order_id': order_id})

@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create an order directly (for fixed price listings)"""
    data = request.json
    conn = get_db_connection()
    
    # Get listing info
    listing = conn.execute('''
        SELECT seller_id, asking_price 
        FROM sale_listings 
        WHERE listing_id = ? AND status = 'active'
    ''', (data['listing_id'],)).fetchone()
    
    if not listing:
        conn.close()
        return jsonify({'error': 'Listing not available'}), 400
    
    # Create order
    cursor = conn.execute('''
        INSERT INTO orders (listing_id, buyer_id, seller_id, final_price, meetup_location, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data['listing_id'], data['buyer_id'], listing['seller_id'], 
          listing['asking_price'], data.get('meetup_location'), data.get('notes')))
    
    order_id = cursor.lastrowid
    
    # Update listing status
    conn.execute('UPDATE sale_listings SET status = ? WHERE listing_id = ?', 
                ('sold', data['listing_id']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'order_id': order_id}), 201

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    """Get order details"""
    conn = get_db_connection()
    
    order = conn.execute('''
        SELECT o.*, 
               sl.title as item_title,
               buyer.username as buyer_name, buyer.phone as buyer_phone,
               seller.username as seller_name, seller.phone as seller_phone
        FROM orders o
        JOIN sale_listings sl ON o.listing_id = sl.listing_id
        JOIN users buyer ON o.buyer_id = buyer.user_id
        JOIN users seller ON o.seller_id = seller.user_id
        WHERE o.order_id = ?
    ''', (order_id,)).fetchone()
    
    conn.close()
    
    if order:
        return jsonify(dict_from_row(order))
    return jsonify({'error': 'Order not found'}), 404

@app.route('/api/users/<int:user_id>/orders', methods=['GET'])
def get_user_orders(user_id):
    """Get all orders for a user (as buyer or seller)"""
    role = request.args.get('role', 'all')  # 'buyer', 'seller', or 'all'
    
    conn = get_db_connection()
    
    if role == 'buyer':
        condition = 'o.buyer_id = ?'
    elif role == 'seller':
        condition = 'o.seller_id = ?'
    else:
        condition = '(o.buyer_id = ? OR o.seller_id = ?)'
    
    query = f'''
        SELECT o.*, sl.title as item_title, sl.asking_price,
               buyer.username as buyer_name, seller.username as seller_name,
               (SELECT image_url FROM item_images 
                WHERE item_id = (SELECT item_id FROM sale_listings WHERE listing_id = o.listing_id)
                AND is_primary = 1 LIMIT 1) as image_url
        FROM orders o
        JOIN sale_listings sl ON o.listing_id = sl.listing_id
        JOIN users buyer ON o.buyer_id = buyer.user_id
        JOIN users seller ON o.seller_id = seller.user_id
        WHERE {condition}
        ORDER BY o.created_at DESC
    '''
    
    params = (user_id, user_id) if role == 'all' else (user_id,)
    orders = conn.execute(query, params).fetchall()
    conn.close()
    
    return jsonify([dict_from_row(order) for order in orders])

@app.route('/api/payments', methods=['POST'])
def create_payment():
    """Create a payment record"""
    data = request.json
    conn = get_db_connection()
    
    cursor = conn.execute('''
        INSERT INTO payments (order_id, payer_id, payment_amount, payment_method, 
                            transaction_id, payment_status, payment_time)
        VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    ''', (data['order_id'], data['payer_id'], data['payment_amount'],
          data['payment_method'], data.get('transaction_id'), 
          data.get('payment_status', 'completed')))
    
    payment_id = cursor.lastrowid
    
    # Update order status
    conn.execute('UPDATE orders SET order_status = ? WHERE order_id = ?', 
                ('confirmed', data['order_id']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'payment_id': payment_id}), 201

# ============== 4. REVIEW MODULE ==============

@app.route('/api/reviews', methods=['POST'])
def create_review():
    """Create a review for a completed transaction"""
    data = request.json
    conn = get_db_connection()
    
    cursor = conn.execute('''
        INSERT INTO reviews (order_id, reviewer_id, reviewee_id, rating, comment, evidence_url)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data['order_id'], data['reviewer_id'], data['reviewee_id'],
          data['rating'], data.get('comment'), data.get('evidence_url')))
    
    review_id = cursor.lastrowid
    
    # Update reviewee's rating
    avg_rating = conn.execute('''
        SELECT AVG(rating) as avg_rating, COUNT(*) as total
        FROM reviews 
        WHERE reviewee_id = ?
    ''', (data['reviewee_id'],)).fetchone()
    
    conn.execute('''
        UPDATE users 
        SET rating = ?, total_sales = total_sales + 1
        WHERE user_id = ?
    ''', (round(avg_rating['avg_rating'], 2), data['reviewee_id']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'review_id': review_id}), 201

@app.route('/api/users/<int:user_id>/reviews', methods=['GET'])
def get_user_reviews(user_id):
    """Get all reviews for a user"""
    conn = get_db_connection()
    
    reviews = conn.execute('''
        SELECT r.*, 
               reviewer.username as reviewer_name, reviewer.avatar_url as reviewer_avatar,
               o.listing_id, sl.title as item_title
        FROM reviews r
        JOIN users reviewer ON r.reviewer_id = reviewer.user_id
        JOIN orders o ON r.order_id = o.order_id
        JOIN sale_listings sl ON o.listing_id = sl.listing_id
        WHERE r.reviewee_id = ?
        ORDER BY r.created_at DESC
    ''', (user_id,)).fetchall()
    
    conn.close()
    
    return jsonify([dict_from_row(review) for review in reviews])

@app.route('/api/reports', methods=['POST'])
def create_report():
    """Submit a report"""
    data = request.json
    conn = get_db_connection()
    
    cursor = conn.execute('''
        INSERT INTO reports (reporter_id, reported_user_id, listing_id, 
                           report_type, description, evidence_url)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data['reporter_id'], data.get('reported_user_id'), data.get('listing_id'),
          data['report_type'], data['description'], data.get('evidence_url')))
    
    report_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'report_id': report_id}), 201

# ============== 5. OTHER FEATURES MODULE ==============

@app.route('/api/favorites', methods=['POST'])
def add_favorite():
    """Add listing to favorites"""
    data = request.json
    conn = get_db_connection()
    
    try:
        cursor = conn.execute('''
            INSERT INTO favorites (user_id, listing_id)
            VALUES (?, ?)
        ''', (data['user_id'], data['listing_id']))
        
        favorite_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'favorite_id': favorite_id}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'success': False, 'message': 'Already in favorites'}), 400

@app.route('/api/favorites/<int:favorite_id>', methods=['DELETE'])
def remove_favorite(favorite_id):
    """Remove from favorites"""
    conn = get_db_connection()
    conn.execute('DELETE FROM favorites WHERE favorite_id = ?', (favorite_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/users/<int:user_id>/favorites', methods=['GET'])
def get_user_favorites(user_id):
    """Get user's favorite listings"""
    conn = get_db_connection()
    
    favorites = conn.execute('''
        SELECT f.favorite_id, sl.*, pi.item_name, pi.category,
               (SELECT image_url FROM item_images WHERE item_id = pi.item_id AND is_primary = 1 LIMIT 1) as image_url
        FROM favorites f
        JOIN sale_listings sl ON f.listing_id = sl.listing_id
        JOIN physical_items pi ON sl.item_id = pi.item_id
        WHERE f.user_id = ? AND sl.status = 'active'
        ORDER BY f.created_at DESC
    ''', (user_id,)).fetchall()
    
    conn.close()
    
    return jsonify([dict_from_row(fav) for fav in favorites])

@app.route('/api/messages', methods=['POST'])
def send_message():
    """Send a private message"""
    data = request.json
    conn = get_db_connection()
    
    cursor = conn.execute('''
        INSERT INTO private_messages (sender_id, receiver_id, listing_id, message_text)
        VALUES (?, ?, ?, ?)
    ''', (data['sender_id'], data['receiver_id'], data.get('listing_id'), data['message_text']))
    
    message_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message_id': message_id}), 201

@app.route('/api/users/<int:user_id>/messages', methods=['GET'])
def get_user_messages(user_id):
    """Get user's messages (conversations)"""
    conn = get_db_connection()
    
    messages = conn.execute('''
        SELECT pm.*, 
               sender.username as sender_name, sender.avatar_url as sender_avatar,
               receiver.username as receiver_name, receiver.avatar_url as receiver_avatar,
               sl.title as listing_title
        FROM private_messages pm
        JOIN users sender ON pm.sender_id = sender.user_id
        JOIN users receiver ON pm.receiver_id = receiver.user_id
        LEFT JOIN sale_listings sl ON pm.listing_id = sl.listing_id
        WHERE pm.sender_id = ? OR pm.receiver_id = ?
        ORDER BY pm.sent_time DESC
    ''', (user_id, user_id)).fetchall()
    
    conn.close()
    
    return jsonify([dict_from_row(msg) for msg in messages])

@app.route('/api/messages/<int:message_id>/read', methods=['PUT'])
def mark_message_read(message_id):
    """Mark message as read"""
    conn = get_db_connection()
    conn.execute('UPDATE private_messages SET is_read = 1 WHERE message_id = ?', (message_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

# ============== STATISTICS & DASHBOARD ==============

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get platform statistics"""
    conn = get_db_connection()
    
    stats = {
        'total_users': conn.execute('SELECT COUNT(*) as count FROM users').fetchone()['count'],
        'active_listings': conn.execute('SELECT COUNT(*) as count FROM sale_listings WHERE status = "active"').fetchone()['count'],
        'total_orders': conn.execute('SELECT COUNT(*) as count FROM orders').fetchone()['count'],
        'total_transactions': conn.execute('SELECT SUM(final_price) as total FROM orders WHERE order_status = "completed"').fetchone()['total'] or 0,
    }
    
    conn.close()
    
    return jsonify(stats)

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all product categories with counts"""
    conn = get_db_connection()
    
    categories = conn.execute('''
        SELECT pi.category, COUNT(*) as count
        FROM physical_items pi
        JOIN sale_listings sl ON pi.item_id = sl.item_id
        WHERE sl.status = 'active'
        GROUP BY pi.category
        ORDER BY count DESC
    ''').fetchall()
    
    conn.close()
    
    return jsonify([dict_from_row(cat) for cat in categories])

# ============== ERROR HANDLERS ==============

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# ============== RUN SERVER ==============

if __name__ == '__main__':
    print("🚀 Starting Campus Marketplace API Server...")
    print("📍 Server running on http://localhost:5001")
    app.run(debug=True, port=5001)

