import { useState, useEffect } from 'react';
import { Heart } from 'lucide-react';
import ProductCard from '../components/ProductCard';
import { getUserFavorites, removeFavorite } from '../services/api';

export default function Favorites({ currentUser }) {
  const [favorites, setFavorites] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (currentUser) {
      loadFavorites();
    }
  }, [currentUser]);

  const loadFavorites = async () => {
    try {
      setLoading(true);
      const response = await getUserFavorites(currentUser.user_id);
      setFavorites(response.data);
    } catch (error) {
      console.error('Error loading favorites:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleRemoveFavorite = async (listing) => {
    try {
      await removeFavorite(listing.favorite_id);
      setFavorites(favorites.filter(fav => fav.favorite_id !== listing.favorite_id));
    } catch (error) {
      console.error('Error removing favorite:', error);
    }
  };

  if (!currentUser) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center py-12">
          <p className="text-gray-600">Please login to view your favorites</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold flex items-center space-x-2">
          <Heart className="h-8 w-8 text-red-500" />
          <span>My Favorites</span>
        </h1>
        <p className="text-gray-600 mt-2">
          {favorites.length} item{favorites.length !== 1 ? 's' : ''} saved
        </p>
      </div>

      {loading ? (
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      ) : favorites.length === 0 ? (
        <div className="text-center py-12">
          <Heart className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600 text-lg">No favorites yet</p>
          <p className="text-gray-500 mt-2">
            Start browsing and save items you're interested in
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {favorites.map((listing) => (
            <ProductCard
              key={listing.favorite_id}
              listing={listing}
              onFavorite={() => handleRemoveFavorite(listing)}
            />
          ))}
        </div>
      )}
    </div>
  );
}

