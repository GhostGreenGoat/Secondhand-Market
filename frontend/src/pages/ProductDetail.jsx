import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { MapPin, Eye, Tag, Clock, DollarSign, Send, MessageCircle, Heart } from 'lucide-react';
import { getListingDetail, placeBid, createOrder, addFavorite, sendMessage } from '../services/api';

export default function ProductDetail({ currentUser }) {
  const { id } = useParams();
  const navigate = useNavigate();
  const [listing, setListing] = useState(null);
  const [loading, setLoading] = useState(true);
  const [bidAmount, setBidAmount] = useState('');
  const [bidMessage, setBidMessage] = useState('');
  const [message, setMessage] = useState('');
  const [showMessageBox, setShowMessageBox] = useState(false);

  useEffect(() => {
    loadListing();
  }, [id]);

  const loadListing = async () => {
    try {
      setLoading(true);
      const response = await getListingDetail(id);
      setListing(response.data);
      setBidAmount(response.data.asking_price);
    } catch (error) {
      console.error('Error loading listing:', error);
    } finally {
      setLoading(false);
    }
  };

  const handlePlaceBid = async () => {
    if (!currentUser) {
      alert('Please login to place a bid');
      navigate('/login');
      return;
    }

    if (!bidAmount || parseFloat(bidAmount) <= 0) {
      alert('Please enter a valid bid amount');
      return;
    }

    try {
      await placeBid({
        listing_id: listing.listing_id,
        bidder_id: currentUser.user_id,
        bid_amount: parseFloat(bidAmount),
        message: bidMessage,
      });
      alert('Bid placed successfully! The seller will be notified.');
      loadListing(); // Reload to show new bid
      setBidMessage('');
    } catch (error) {
      console.error('Error placing bid:', error);
      alert('Error placing bid. Please try again.');
    }
  };

  const handleBuyNow = async () => {
    if (!currentUser) {
      alert('Please login to buy');
      navigate('/login');
      return;
    }

    if (listing.listing_type === 'negotiable' || listing.listing_type === 'auction') {
      alert('This item requires negotiation. Please place a bid instead.');
      return;
    }

    const confirmed = window.confirm(
      `Confirm purchase of "${listing.title}" for $${listing.asking_price}?`
    );

    if (!confirmed) return;

    try {
      const response = await createOrder({
        listing_id: listing.listing_id,
        buyer_id: currentUser.user_id,
        notes: 'Direct purchase',
      });
      alert('Order created successfully!');
      navigate(`/orders`);
    } catch (error) {
      console.error('Error creating order:', error);
      alert('Error creating order. The item may no longer be available.');
    }
  };

  const handleAddFavorite = async () => {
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
      }
    }
  };

  const handleSendMessage = async () => {
    if (!currentUser) {
      alert('Please login to send messages');
      return;
    }

    if (!message.trim()) {
      alert('Please enter a message');
      return;
    }

    try {
      await sendMessage({
        sender_id: currentUser.user_id,
        receiver_id: listing.seller_id,
        listing_id: listing.listing_id,
        message_text: message,
      });
      alert('Message sent!');
      setMessage('');
      setShowMessageBox(false);
    } catch (error) {
      console.error('Error sending message:', error);
      alert('Error sending message');
    }
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (!listing) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center py-12">
          <p className="text-gray-600 text-lg">Listing not found</p>
        </div>
      </div>
    );
  }

  const defaultImage = 'https://images.unsplash.com/photo-1560393464-5c69a73c5770?w=800';

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Images Section */}
        <div>
          <div className="card">
            <img
              src={listing.images?.[0]?.image_url || defaultImage}
              alt={listing.title}
              className="w-full h-96 object-cover rounded-lg mb-4"
              onError={(e) => {
                e.target.src = defaultImage;
              }}
            />
            
            {listing.images && listing.images.length > 1 && (
              <div className="grid grid-cols-4 gap-2">
                {listing.images.slice(1, 5).map((img, idx) => (
                  <img
                    key={idx}
                    src={img.image_url}
                    alt={`${listing.title} ${idx + 2}`}
                    className="w-full h-20 object-cover rounded cursor-pointer hover:opacity-75 transition"
                    onError={(e) => {
                      e.target.src = defaultImage;
                    }}
                  />
                ))}
              </div>
            )}
          </div>

          {/* Seller Info */}
          <div className="card mt-4">
            <h3 className="font-semibold text-lg mb-4">Seller Information</h3>
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                <div className="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center">
                  <span className="text-primary-600 font-bold text-lg">
                    {listing.seller_name?.[0]?.toUpperCase()}
                  </span>
                </div>
                <div>
                  <p className="font-semibold">{listing.seller_name}</p>
                  <div className="flex items-center space-x-2">
                    <span className="text-yellow-500 flex items-center">
                      ★ {listing.seller_rating || 5.0}
                    </span>
                    <span className="text-gray-500 text-sm">
                      ({listing.seller_sales || 0} sales)
                    </span>
                  </div>
                  <p className="text-sm text-gray-600">{listing.school}</p>
                </div>
              </div>
              
              <button
                onClick={() => setShowMessageBox(!showMessageBox)}
                className="btn btn-outline flex items-center space-x-2"
              >
                <MessageCircle className="h-4 w-4" />
                <span>Contact</span>
              </button>
            </div>

            {showMessageBox && (
              <div className="mt-4 pt-4 border-t">
                <textarea
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  placeholder="Type your message..."
                  className="input mb-2"
                  rows="3"
                />
                <button onClick={handleSendMessage} className="btn btn-primary w-full">
                  Send Message
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Details Section */}
        <div>
          <div className="card">
            <div className="flex items-start justify-between mb-4">
              <div>
                <h1 className="text-3xl font-bold mb-2">{listing.title}</h1>
                <div className="flex items-center space-x-4 text-gray-600 text-sm">
                  <span className="flex items-center space-x-1">
                    <Eye className="h-4 w-4" />
                    <span>{listing.views_count} views</span>
                  </span>
                  <span className="flex items-center space-x-1">
                    <Clock className="h-4 w-4" />
                    <span>{new Date(listing.created_at).toLocaleDateString()}</span>
                  </span>
                </div>
              </div>
              
              <button onClick={handleAddFavorite} className="p-2 hover:bg-gray-100 rounded-full transition">
                <Heart className="h-6 w-6 text-red-500" />
              </button>
            </div>

            {/* Price */}
            <div className="bg-primary-50 p-4 rounded-lg mb-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-600 text-sm">Asking Price</p>
                  <p className="text-4xl font-bold text-primary-600">
                    ${listing.asking_price}
                  </p>
                  {listing.min_price && (
                    <p className="text-sm text-gray-600 mt-1">
                      Min price: ${listing.min_price}
                    </p>
                  )}
                </div>
                <div className="text-right">
                  <span className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                    listing.listing_type === 'auction' ? 'bg-red-100 text-red-700' :
                    listing.listing_type === 'negotiable' ? 'bg-blue-100 text-blue-700' :
                    'bg-green-100 text-green-700'
                  }`}>
                    {listing.listing_type === 'auction' ? 'Auction' :
                     listing.listing_type === 'negotiable' ? 'Negotiable' : 'Fixed Price'}
                  </span>
                </div>
              </div>
            </div>

            {/* Item Details */}
            <div className="space-y-3 mb-6">
              <div className="flex items-center justify-between py-2 border-b">
                <span className="text-gray-600 flex items-center space-x-2">
                  <Tag className="h-4 w-4" />
                  <span>Category</span>
                </span>
                <span className="font-medium">{listing.category}</span>
              </div>
              
              <div className="flex items-center justify-between py-2 border-b">
                <span className="text-gray-600">Condition</span>
                <span className="font-medium capitalize">
                  {listing.item_condition?.replace('_', ' ')}
                </span>
              </div>
              
              {listing.brand && (
                <div className="flex items-center justify-between py-2 border-b">
                  <span className="text-gray-600">Brand</span>
                  <span className="font-medium">{listing.brand}</span>
                </div>
              )}
              
              {listing.meetup_location && (
                <div className="flex items-center justify-between py-2 border-b">
                  <span className="text-gray-600 flex items-center space-x-2">
                    <MapPin className="h-4 w-4" />
                    <span>Meetup Location</span>
                  </span>
                  <span className="font-medium">{listing.meetup_location}</span>
                </div>
              )}
            </div>

            {/* Description */}
            <div className="mb-6">
              <h3 className="font-semibold text-lg mb-2">Description</h3>
              <p className="text-gray-700 whitespace-pre-line">{listing.description}</p>
            </div>

            {/* Action Buttons */}
            {currentUser?.user_id !== listing.seller_id && (
              <div className="space-y-4">
                {listing.listing_type === 'fixed' ? (
                  <button onClick={handleBuyNow} className="btn btn-primary w-full text-lg py-3">
                    Buy Now - ${listing.asking_price}
                  </button>
                ) : (
                  <>
                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Your Offer
                      </label>
                      <div className="flex items-center space-x-2">
                        <div className="relative flex-1">
                          <DollarSign className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                          <input
                            type="number"
                            value={bidAmount}
                            onChange={(e) => setBidAmount(e.target.value)}
                            placeholder="Enter your bid"
                            className="input pl-10"
                            min={listing.min_price || 0}
                          />
                        </div>
                      </div>
                    </div>

                    <div>
                      <label className="block text-sm font-medium text-gray-700 mb-2">
                        Message (optional)
                      </label>
                      <textarea
                        value={bidMessage}
                        onChange={(e) => setBidMessage(e.target.value)}
                        placeholder="Add a message to your offer..."
                        className="input"
                        rows="3"
                      />
                    </div>

                    <button onClick={handlePlaceBid} className="btn btn-primary w-full text-lg py-3">
                      <Send className="inline h-5 w-5 mr-2" />
                      Place Bid
                    </button>
                  </>
                )}
              </div>
            )}

            {currentUser?.user_id === listing.seller_id && (
              <div className="bg-yellow-50 p-4 rounded-lg">
                <p className="text-yellow-800 font-medium">This is your listing</p>
              </div>
            )}
          </div>

          {/* Bid History */}
          {listing.bids && listing.bids.length > 0 && (
            <div className="card mt-4">
              <h3 className="font-semibold text-lg mb-4">Bid History</h3>
              <div className="space-y-3">
                {listing.bids.map((bid) => (
                  <div key={bid.bid_id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <div>
                      <p className="font-medium">{bid.bidder_name}</p>
                      <p className="text-sm text-gray-600">
                        {new Date(bid.bid_time).toLocaleString()}
                      </p>
                      {bid.message && (
                        <p className="text-sm text-gray-700 mt-1">{bid.message}</p>
                      )}
                    </div>
                    <div className="text-right">
                      <p className="text-xl font-bold text-primary-600">${bid.bid_amount}</p>
                      <span className={`text-xs px-2 py-1 rounded-full ${
                        bid.status === 'accepted' ? 'bg-green-100 text-green-700' :
                        bid.status === 'rejected' ? 'bg-red-100 text-red-700' :
                        'bg-yellow-100 text-yellow-700'
                      }`}>
                        {bid.status}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

