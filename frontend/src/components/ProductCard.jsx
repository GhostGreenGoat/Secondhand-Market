import { Heart, MapPin, Eye, Tag } from 'lucide-react';
import { Link } from 'react-router-dom';

export default function ProductCard({ listing, onFavorite }) {
  const defaultImage = 'https://images.unsplash.com/photo-1560393464-5c69a73c5770?w=400';
  const imageUrl = listing.image_url || defaultImage;

  return (
    <div className="card hover:shadow-lg transition-shadow duration-200">
      <Link to={`/listings/${listing.listing_id}`}>
        <div className="relative">
          <img
            src={imageUrl}
            alt={listing.title}
            className="w-full h-48 object-cover rounded-lg mb-4"
            onError={(e) => {
              e.target.src = defaultImage;
            }}
          />
          
          {/* Badge for listing type */}
          <div className="absolute top-2 left-2">
            {listing.listing_type === 'auction' && (
              <span className="bg-red-500 text-white text-xs px-2 py-1 rounded-full">
                Auction
              </span>
            )}
            {listing.listing_type === 'negotiable' && (
              <span className="bg-blue-500 text-white text-xs px-2 py-1 rounded-full">
                Negotiable
              </span>
            )}
            {listing.listing_type === 'fixed' && (
              <span className="bg-green-500 text-white text-xs px-2 py-1 rounded-full">
                Fixed Price
              </span>
            )}
          </div>

          {/* Favorite button */}
          <button
            onClick={(e) => {
              e.preventDefault();
              onFavorite && onFavorite(listing);
            }}
            className="absolute top-2 right-2 bg-white p-2 rounded-full shadow-md hover:bg-gray-100 transition"
          >
            <Heart className="h-5 w-5 text-gray-600" />
          </button>
        </div>
      </Link>

      <Link to={`/listings/${listing.listing_id}`}>
        <h3 className="font-semibold text-lg mb-2 hover:text-primary-600 transition">
          {listing.title}
        </h3>
      </Link>

      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center space-x-1 text-gray-600">
          <Tag className="h-4 w-4" />
          <span className="text-sm">{listing.category}</span>
        </div>
        <span className="text-xs text-gray-500 capitalize">
          {listing.item_condition?.replace('_', ' ')}
        </span>
      </div>

      <div className="flex items-center justify-between mb-3">
        <span className="text-2xl font-bold text-primary-600">
          ${listing.asking_price}
        </span>
        <div className="flex items-center space-x-1 text-gray-500">
          <Eye className="h-4 w-4" />
          <span className="text-sm">{listing.views_count || 0}</span>
        </div>
      </div>

      <div className="border-t pt-3">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <div className="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center">
              <span className="text-primary-600 font-semibold text-sm">
                {listing.seller_name?.[0]?.toUpperCase() || 'U'}
              </span>
            </div>
            <div>
              <p className="text-sm font-medium text-gray-700">{listing.seller_name}</p>
              <div className="flex items-center space-x-1">
                <span className="text-yellow-500">★</span>
                <span className="text-xs text-gray-500">{listing.seller_rating || 5.0}</span>
              </div>
            </div>
          </div>

          {listing.meetup_location && (
            <div className="flex items-center space-x-1 text-gray-500">
              <MapPin className="h-3 w-3" />
              <span className="text-xs truncate max-w-[100px]">
                {listing.meetup_location}
              </span>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

