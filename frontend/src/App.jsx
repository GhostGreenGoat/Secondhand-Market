import { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import ProductDetail from './pages/ProductDetail';
import Login from './pages/Login';
import Register from './pages/Register';
import Orders from './pages/Orders';
import Favorites from './pages/Favorites';
import Messages from './pages/Messages';

function App() {
  const [currentUser, setCurrentUser] = useState(null);

  // Load user from localStorage on mount
  useEffect(() => {
    const savedUser = localStorage.getItem('currentUser');
    if (savedUser) {
      setCurrentUser(JSON.parse(savedUser));
    }
  }, []);

  const handleLogin = (user) => {
    setCurrentUser(user);
    localStorage.setItem('currentUser', JSON.stringify(user));
  };

  const handleLogout = () => {
    setCurrentUser(null);
    localStorage.removeItem('currentUser');
  };

  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Navbar currentUser={currentUser} onLogout={handleLogout} />
        
        <main>
          <Routes>
            <Route path="/" element={<Home currentUser={currentUser} />} />
            <Route path="/listings/:id" element={<ProductDetail currentUser={currentUser} />} />
            <Route 
              path="/login" 
              element={
                currentUser ? <Navigate to="/" /> : <Login onLogin={handleLogin} />
              } 
            />
            <Route 
              path="/register" 
              element={
                currentUser ? <Navigate to="/" /> : <Register onLogin={handleLogin} />
              } 
            />
            <Route path="/orders" element={<Orders currentUser={currentUser} />} />
            <Route path="/favorites" element={<Favorites currentUser={currentUser} />} />
            <Route path="/messages" element={<Messages currentUser={currentUser} />} />
            <Route path="*" element={<Navigate to="/" />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="bg-white border-t mt-16">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              <div>
                <h3 className="font-semibold text-lg mb-4">Campus Marketplace</h3>
                <p className="text-gray-600 text-sm">
                  A trusted platform for buying and selling secondhand items within the university community.
                </p>
              </div>
              
              <div>
                <h3 className="font-semibold text-lg mb-4">Features</h3>
                <ul className="space-y-2 text-sm text-gray-600">
                  <li>• Verified campus users</li>
                  <li>• Secure transactions</li>
                  <li>• Price negotiation & bidding</li>
                  <li>• Review system</li>
                  <li>• Private messaging</li>
                </ul>
              </div>
              
              <div>
                <h3 className="font-semibold text-lg mb-4">Database Tables</h3>
                <ul className="space-y-1 text-xs text-gray-600">
                  <li>✓ Users & Campus Locations</li>
                  <li>✓ Sale Listings & Items</li>
                  <li>✓ Bids, Orders & Payments</li>
                  <li>✓ Reviews & Reports</li>
                  <li>✓ Favorites & Messages</li>
                </ul>
              </div>
            </div>
            
            <div className="mt-8 pt-8 border-t text-center text-sm text-gray-600">
              <p>© 2024 Campus Marketplace Demo - Database Project Group 10</p>
              <p className="mt-1">Built with React, Flask & SQLite</p>
            </div>
          </div>
        </footer>
      </div>
    </Router>
  );
}

export default App;

