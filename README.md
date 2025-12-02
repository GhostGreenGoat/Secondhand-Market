# 🎓 Campus Marketplace - Secondhand Trading Platform

A comprehensive database management system (DBMS) demo for a campus secondhand trading platform. This project demonstrates the complete user transaction lifecycle with features including user registration, item listing, bidding, order processing, payments, reviews, and messaging.

## 📋 Project Overview

This project implements a full-stack web application based on our database design report for Group 10. It showcases:

- **13 Database Tables** with proper relationships and constraints
- **RESTful API** with Flask backend
- **Modern React Frontend** with TailwindCSS
- **SQLite Database** for easy deployment
- **Complete User Flow** from registration to review

## 🏗️ Architecture

### Technology Stack

**Backend:**
- Python Flask (REST API)
- SQLite3 (Database)
- Flask-CORS (Cross-origin support)

**Frontend:**
- React 18 with Vite
- TailwindCSS (Styling)
- React Router (Navigation)
- Axios (HTTP client)
- Lucide React (Icons)

### Database Schema

The system includes 13 interconnected tables:

1. **campus_locations** - Campus location information
2. **users** - User accounts and profiles
3. **addresses** - User address management
4. **physical_items** - Physical item details
5. **sale_listings** - Sale listing information
6. **item_images** - Product images
7. **bids** - Price negotiation/bidding
8. **orders** - Transaction records
9. **payments** - Payment processing
10. **reviews** - User feedback system
11. **reports** - Content moderation
12. **favorites** - Saved items
13. **private_messages** - User communication

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Installation & Setup

#### 1. Backend Setup

```bash
# Navigate to backend directory
cd campus-marketplace-demo/backend

# Install Python dependencies
pip install -r requirements.txt

# Initialize database and seed demo data
python database.py
python seed_data.py

# Start Flask server
python app.py
```

The backend server will run on `http://localhost:5000`

#### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd campus-marketplace-demo/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will run on `http://localhost:3000`

### 3. Access the Application

Open your browser and navigate to:
```
http://localhost:3000
```

## 👤 Demo Accounts

The system comes pre-loaded with demo accounts for testing:

| Username | Password | Role |
|----------|----------|------|
| alice_wang | pass123 | Computer Science Student |
| bob_chen | pass123 | Business Student |
| carol_li | pass123 | Psychology Student |
| david_zhang | pass123 | Engineering Student |
| emma_liu | pass123 | Biology Student |

## ✨ Core Features

### 1. User Registration & Authentication Module
- User registration with campus location
- Login/logout functionality
- Profile management
- Campus-specific verification

### 2. Item Listing Module
- Create new listings with images
- Multiple listing types:
  - **Fixed Price** - Direct purchase
  - **Negotiable** - Price discussion
  - **Auction** - Competitive bidding
- Category management
- Search and filter functionality
- View tracking

### 3. Transaction Module
- Place bids with messages
- Accept/reject bids
- Direct purchase for fixed-price items
- Order creation and management
- Meetup location coordination
- Payment processing simulation

### 4. Review Module
- Post-transaction reviews
- Rating system (1-5 stars)
- Comment functionality
- User reputation tracking
- Report inappropriate content

### 5. Auxiliary Features
- Favorites/Wishlist
- Private messaging between users
- Address management
- Order history (as buyer and seller)
- Real-time statistics

## 📊 Key User Flows

### Buying Flow
1. Browse listings or search for items
2. View detailed product information
3. Contact seller or place bid
4. Negotiate price if applicable
5. Complete purchase
6. Leave review after transaction

### Selling Flow
1. Register and login
2. Create new listing with details and images
3. Set price and listing type
4. Receive and review bids
5. Accept bid or wait for purchase
6. Coordinate meetup
7. Complete transaction

## 🗄️ Database Features

### Data Integrity
- Foreign key constraints
- Check constraints for ratings and prices
- Unique constraints for usernames and emails
- Cascade delete rules

### Performance Optimization
- Indexes on frequently queried columns
- Efficient JOIN operations
- Row-level data access by name

### Relationships
- One-to-Many: Users → Listings, Listings → Bids
- Many-to-One: Listings → Items, Orders → Payments
- Many-to-Many: Users ↔ Favorites ↔ Listings

## 📱 API Endpoints

### Authentication
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - User login
- `GET /api/users/:id` - Get user profile

### Listings
- `GET /api/listings` - Get all listings (with filters)
- `GET /api/listings/:id` - Get listing details
- `POST /api/listings` - Create new listing

### Transactions
- `POST /api/bids` - Place a bid
- `PUT /api/bids/:id/accept` - Accept a bid
- `POST /api/orders` - Create order
- `GET /api/users/:id/orders` - Get user orders

### Social Features
- `POST /api/reviews` - Create review
- `POST /api/favorites` - Add to favorites
- `POST /api/messages` - Send message
- `POST /api/reports` - Submit report

### Utilities
- `GET /api/statistics` - Platform statistics
- `GET /api/categories` - Product categories
- `GET /api/campus-locations` - Campus locations

## 🎨 Frontend Components

### Pages
- **Home** - Browse listings with search and filters
- **ProductDetail** - Detailed item view with bidding
- **Login/Register** - Authentication
- **Orders** - Transaction history
- **Favorites** - Saved items
- **Messages** - Private conversations

### Reusable Components
- **Navbar** - Navigation with user menu
- **ProductCard** - Grid item display
- **Filters** - Search and category filters

## 📈 Demo Data

The system includes realistic mock data:
- 10 users with profiles
- 15 product listings across categories
- Sample bids and transactions
- Review history
- Private messages
- Campus locations

## 🔒 Security Considerations

This is a **demo project** for educational purposes. Production deployment would require:

- Password hashing (bcrypt)
- JWT authentication
- Input sanitization
- XSS protection
- CSRF tokens
- SQL injection prevention (parameterized queries)
- File upload validation
- Rate limiting

## 🛠️ Development

### Project Structure
```
campus-marketplace-demo/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── database.py         # Database schema & init
│   ├── seed_data.py        # Mock data generator
│   └── requirements.txt    # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API service layer
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

### Building for Production

**Backend:**
```bash
# Use a production WSGI server
pip install gunicorn
gunicorn app:app
```

**Frontend:**
```bash
npm run build
# Serve the dist/ folder with nginx or similar
```

## 📝 Notes

- This project uses **SQLite** for simplicity and portability
- No external database server required
- Perfect for demos and presentations
- All data resets when you re-run `seed_data.py`

## 🎯 Educational Goals

This project demonstrates:
1. ✅ Comprehensive database design with 13 tables
2. ✅ Complex relationships (1:1, 1:N, N:M)
3. ✅ Transaction lifecycle management
4. ✅ RESTful API design patterns
5. ✅ Modern frontend architecture
6. ✅ User authentication flow
7. ✅ Real-world feature implementation

## 👥 Credits

**Database Project - Group 10**

This project implements the database design from our group's research paper on campus secondhand trading platforms.

## 📄 License

This project is created for educational purposes as part of a university database course.

## 🤝 Contributing

This is a course project demo. For improvements or questions, please contact the project team.

---

**Happy Trading! 🎓📚💻**

