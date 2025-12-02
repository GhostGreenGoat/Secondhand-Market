#!/bin/bash

echo "🎓 Campus Marketplace - Starting Demo..."
echo ""

# Color codes
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get the directory where the script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo -e "${BLUE}Step 1: Checking prerequisites...${NC}"
command -v python3 >/dev/null 2>&1 || { echo "❌ Python 3 is required but not installed. Aborting." >&2; exit 1; }
command -v node >/dev/null 2>&1 || { echo "❌ Node.js is required but not installed. Aborting." >&2; exit 1; }
echo "✅ Prerequisites check passed"
echo ""

echo -e "${BLUE}Step 2: Setting up backend...${NC}"
cd "$SCRIPT_DIR/backend"

# Install Python dependencies
echo "Installing Python dependencies..."
pip3 install -q -r requirements.txt

# Initialize database
if [ ! -f "campus_marketplace.db" ]; then
    echo "Creating database schema..."
    python3 database.py
    echo "Seeding demo data..."
    python3 seed_data.py
else
    echo "✅ Database already exists"
fi
echo ""

echo -e "${BLUE}Step 3: Setting up frontend...${NC}"
cd "$SCRIPT_DIR/frontend"

# Install Node dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies (this may take a few minutes)..."
    npm install
else
    echo "✅ Node modules already installed"
fi
echo ""

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}   Setup Complete! Starting servers...${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${YELLOW}Please open TWO terminal windows:${NC}"
echo ""
echo -e "${BLUE}Terminal 1 - Backend:${NC}"
echo "  cd $SCRIPT_DIR/backend"
echo "  python3 app.py"
echo ""
echo -e "${BLUE}Terminal 2 - Frontend:${NC}"
echo "  cd $SCRIPT_DIR/frontend"
echo "  npm run dev"
echo ""
echo -e "${GREEN}Then open your browser to: http://localhost:3000${NC}"
echo ""
echo -e "${YELLOW}Demo accounts (password: pass123):${NC}"
echo "  • alice_wang"
echo "  • bob_chen"
echo "  • carol_li"
echo ""
echo "Happy trading! 🎉"

