import { useState, useEffect } from 'react';
import { Package, Clock, CheckCircle, XCircle } from 'lucide-react';
import { getUserOrders } from '../services/api';
import { Link } from 'react-router-dom';

export default function Orders({ currentUser }) {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all'); // 'all', 'buyer', 'seller'

  useEffect(() => {
    if (currentUser) {
      loadOrders();
    }
  }, [currentUser, filter]);

  const loadOrders = async () => {
    try {
      setLoading(true);
      const response = await getUserOrders(currentUser.user_id, filter);
      setOrders(response.data);
    } catch (error) {
      console.error('Error loading orders:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-5 w-5 text-green-500" />;
      case 'pending':
        return <Clock className="h-5 w-5 text-yellow-500" />;
      case 'cancelled':
        return <XCircle className="h-5 w-5 text-red-500" />;
      default:
        return <Package className="h-5 w-5 text-blue-500" />;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800';
      case 'pending':
        return 'bg-yellow-100 text-yellow-800';
      case 'confirmed':
        return 'bg-blue-100 text-blue-800';
      case 'cancelled':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  if (!currentUser) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center py-12">
          <p className="text-gray-600">Please login to view your orders</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-4">My Orders</h1>
        
        {/* Filter Tabs */}
        <div className="flex space-x-2 border-b">
          <button
            onClick={() => setFilter('all')}
            className={`px-4 py-2 font-medium transition ${
              filter === 'all'
                ? 'border-b-2 border-primary-600 text-primary-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            All Orders
          </button>
          <button
            onClick={() => setFilter('buyer')}
            className={`px-4 py-2 font-medium transition ${
              filter === 'buyer'
                ? 'border-b-2 border-primary-600 text-primary-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            Purchases
          </button>
          <button
            onClick={() => setFilter('seller')}
            className={`px-4 py-2 font-medium transition ${
              filter === 'seller'
                ? 'border-b-2 border-primary-600 text-primary-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            Sales
          </button>
        </div>
      </div>

      {loading ? (
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      ) : orders.length === 0 ? (
        <div className="text-center py-12">
          <Package className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600 text-lg">No orders yet</p>
          <Link to="/" className="btn btn-primary mt-4">
            Start Shopping
          </Link>
        </div>
      ) : (
        <div className="space-y-4">
          {orders.map((order) => {
            const isBuyer = order.buyer_id === currentUser.user_id;
            const defaultImage = 'https://images.unsplash.com/photo-1560393464-5c69a73c5770?w=400';

            return (
              <div key={order.order_id} className="card hover:shadow-md transition">
                <div className="flex items-start space-x-4">
                  {/* Order Image */}
                  <img
                    src={order.image_url || defaultImage}
                    alt={order.item_title}
                    className="w-24 h-24 object-cover rounded-lg"
                    onError={(e) => {
                      e.target.src = defaultImage;
                    }}
                  />

                  {/* Order Details */}
                  <div className="flex-1">
                    <div className="flex items-start justify-between mb-2">
                      <div>
                        <Link
                          to={`/listings/${order.listing_id}`}
                          className="text-lg font-semibold hover:text-primary-600 transition"
                        >
                          {order.item_title}
                        </Link>
                        <p className="text-sm text-gray-600">
                          Order #{order.order_id}
                        </p>
                      </div>
                      
                      <div className="text-right">
                        <p className="text-2xl font-bold text-primary-600">
                          ${order.final_price}
                        </p>
                        <span className={`inline-block px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(order.order_status)}`}>
                          {order.order_status}
                        </span>
                      </div>
                    </div>

                    <div className="grid grid-cols-2 gap-4 text-sm">
                      <div>
                        <p className="text-gray-600">
                          {isBuyer ? 'Seller' : 'Buyer'}
                        </p>
                        <p className="font-medium">
                          {isBuyer ? order.seller_name : order.buyer_name}
                        </p>
                      </div>
                      
                      <div>
                        <p className="text-gray-600">Order Date</p>
                        <p className="font-medium">
                          {new Date(order.created_at).toLocaleDateString()}
                        </p>
                      </div>

                      {order.meetup_location && (
                        <div>
                          <p className="text-gray-600">Meetup Location</p>
                          <p className="font-medium">{order.meetup_location}</p>
                        </div>
                      )}

                      <div>
                        <p className="text-gray-600">Delivery Method</p>
                        <p className="font-medium capitalize">
                          {order.delivery_method?.replace('_', ' ')}
                        </p>
                      </div>
                    </div>

                    {order.notes && (
                      <div className="mt-3 p-2 bg-gray-50 rounded text-sm">
                        <p className="text-gray-600">Notes: {order.notes}</p>
                      </div>
                    )}

                    {/* Action Buttons */}
                    <div className="mt-4 flex items-center space-x-2">
                      {order.order_status === 'completed' && (
                        <Link
                          to={`/review/${order.order_id}`}
                          className="btn btn-outline text-sm"
                        >
                          Write Review
                        </Link>
                      )}
                      
                      <Link
                        to={`/listings/${order.listing_id}`}
                        className="btn btn-secondary text-sm"
                      >
                        View Item
                      </Link>

                      {isBuyer && order.buyer_phone && (
                        <a
                          href={`tel:${order.seller_phone}`}
                          className="btn btn-outline text-sm"
                        >
                          Contact Seller
                        </a>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}

