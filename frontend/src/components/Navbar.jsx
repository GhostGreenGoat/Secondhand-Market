import { Link, useNavigate } from 'react-router-dom';
import { ShoppingBag, Heart, MessageCircle, User, Package, LogOut, Home } from 'lucide-react';

export default function Navbar({ currentUser, onLogout }) {
  const navigate = useNavigate();

  const handleLogout = () => {
    onLogout();
    navigate('/');
  };

  return (
    <nav className="bg-white shadow-md sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-2">
            <ShoppingBag className="h-8 w-8 text-primary-600" />
            <span className="text-xl font-bold text-gray-900">Campus Market</span>
          </Link>

          {/* Navigation Links */}
          <div className="flex items-center space-x-6">
            <Link to="/" className="flex items-center space-x-1 text-gray-700 hover:text-primary-600 transition">
              <Home className="h-5 w-5" />
              <span className="hidden sm:inline">Home</span>
            </Link>

            {currentUser ? (
              <>
                <Link to="/favorites" className="flex items-center space-x-1 text-gray-700 hover:text-primary-600 transition">
                  <Heart className="h-5 w-5" />
                  <span className="hidden sm:inline">Favorites</span>
                </Link>
                
                <Link to="/messages" className="flex items-center space-x-1 text-gray-700 hover:text-primary-600 transition">
                  <MessageCircle className="h-5 w-5" />
                  <span className="hidden sm:inline">Messages</span>
                </Link>
                
                <Link to="/orders" className="flex items-center space-x-1 text-gray-700 hover:text-primary-600 transition">
                  <Package className="h-5 w-5" />
                  <span className="hidden sm:inline">Orders</span>
                </Link>

                <div className="relative group">
                  <button className="flex items-center space-x-2 text-gray-700 hover:text-primary-600 transition">
                    <User className="h-5 w-5" />
                    <span className="hidden sm:inline">{currentUser.username}</span>
                  </button>
                  
                  <div className="absolute right-0 mt-2 w-48 bg-white rounded-lg shadow-lg py-2 hidden group-hover:block">
                    <Link to="/profile" className="block px-4 py-2 text-gray-700 hover:bg-gray-100">
                      My Profile
                    </Link>
                    <Link to="/my-listings" className="block px-4 py-2 text-gray-700 hover:bg-gray-100">
                      My Listings
                    </Link>
                    <button
                      onClick={handleLogout}
                      className="w-full text-left px-4 py-2 text-red-600 hover:bg-gray-100 flex items-center space-x-2"
                    >
                      <LogOut className="h-4 w-4" />
                      <span>Logout</span>
                    </button>
                  </div>
                </div>

                <Link to="/create-listing" className="btn btn-primary">
                  Sell Item
                </Link>
              </>
            ) : (
              <div className="flex items-center space-x-3">
                <Link to="/login" className="btn btn-outline">
                  Login
                </Link>
                <Link to="/register" className="btn btn-primary">
                  Sign Up
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}

