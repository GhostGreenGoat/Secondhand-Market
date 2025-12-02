import { useState, useEffect } from 'react';
import { Search, Filter } from 'lucide-react';
import ProductCard from '../components/ProductCard';
import { getListings, getCategories, addFavorite } from '../services/api';

export default function Home({ currentUser }) {
  const [listings, setListings] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('');
  const [priceRange, setPriceRange] = useState({ min: '', max: '' });

  useEffect(() => {
    loadListings();
    loadCategories();
  }, []);

  const loadListings = async (filters = {}) => {
    try {
      setLoading(true);
      const response = await getListings(filters);
      setListings(response.data);
    } catch (error) {
      console.error('Error loading listings:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadCategories = async () => {
    try {
      const response = await getCategories();
      setCategories(response.data);
    } catch (error) {
      console.error('Error loading categories:', error);
    }
  };

  const handleSearch = () => {
    const filters = {
      search: searchTerm,
      category: selectedCategory,
      min_price: priceRange.min,
      max_price: priceRange.max,
    };
    loadListings(filters);
  };

  const handleFavorite = async (listing) => {
    if (!currentUser) {
      alert('Please login to add favorites');
      return;
    }
    
    try {
      await addFavorite({
        user_id: currentUser.user_id,
        listing_id: listing.listing_id,
      });
      alert('Added to favorites!');
    } catch (error) {
      if (error.response?.status === 400) {
        alert('Already in favorites');
      } else {
        console.error('Error adding favorite:', error);
      }
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-primary-600 to-primary-800 rounded-2xl p-8 mb-8 text-white">
        <h1 className="text-4xl font-bold mb-4">Campus Secondhand Market</h1>
        <p className="text-lg mb-6 opacity-90">
          Buy and sell quality secondhand items within your university community
        </p>
        
        {/* Search Bar */}
        <div className="bg-white rounded-lg p-2 flex items-center space-x-2">
          <Search className="h-5 w-5 text-gray-400 ml-2" />
          <input
            type="text"
            placeholder="Search for items..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
            className="flex-1 px-2 py-2 outline-none text-gray-900"
          />
          <button onClick={handleSearch} className="btn btn-primary">
            Search
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="mb-6 card">
        <div className="flex items-center space-x-2 mb-4">
          <Filter className="h-5 w-5 text-gray-600" />
          <h2 className="font-semibold text-lg">Filters</h2>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Category
            </label>
            <select
              value={selectedCategory}
              onChange={(e) => setSelectedCategory(e.target.value)}
              className="input"
            >
              <option value="">All Categories</option>
              {categories.map((cat) => (
                <option key={cat.category} value={cat.category}>
                  {cat.category} ({cat.count})
                </option>
              ))}
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Min Price
            </label>
            <input
              type="number"
              placeholder="$0"
              value={priceRange.min}
              onChange={(e) => setPriceRange({ ...priceRange, min: e.target.value })}
              className="input"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Max Price
            </label>
            <input
              type="number"
              placeholder="$1000"
              value={priceRange.max}
              onChange={(e) => setPriceRange({ ...priceRange, max: e.target.value })}
              className="input"
            />
          </div>
        </div>
        
        <div className="mt-4 flex justify-end space-x-2">
          <button
            onClick={() => {
              setSearchTerm('');
              setSelectedCategory('');
              setPriceRange({ min: '', max: '' });
              loadListings();
            }}
            className="btn btn-secondary"
          >
            Clear Filters
          </button>
          <button onClick={handleSearch} className="btn btn-primary">
            Apply Filters
          </button>
        </div>
      </div>

      {/* Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="card text-center">
          <p className="text-3xl font-bold text-primary-600">{listings.length}</p>
          <p className="text-gray-600">Active Listings</p>
        </div>
        <div className="card text-center">
          <p className="text-3xl font-bold text-primary-600">{categories.length}</p>
          <p className="text-gray-600">Categories</p>
        </div>
        <div className="card text-center">
          <p className="text-3xl font-bold text-primary-600">
            {listings.filter(l => l.listing_type === 'negotiable').length}
          </p>
          <p className="text-gray-600">Negotiable</p>
        </div>
        <div className="card text-center">
          <p className="text-3xl font-bold text-primary-600">
            {listings.filter(l => l.listing_type === 'auction').length}
          </p>
          <p className="text-gray-600">Auctions</p>
        </div>
      </div>

      {/* Listings Grid */}
      {loading ? (
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
          <p className="mt-4 text-gray-600">Loading listings...</p>
        </div>
      ) : listings.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-600 text-lg">No listings found</p>
          <p className="text-gray-500 mt-2">Try adjusting your search filters</p>
        </div>
      ) : (
        <>
          <h2 className="text-2xl font-bold mb-6">
            Available Items ({listings.length})
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {listings.map((listing) => (
              <ProductCard
                key={listing.listing_id}
                listing={listing}
                onFavorite={handleFavorite}
              />
            ))}
          </div>
        </>
      )}
    </div>
  );
}

