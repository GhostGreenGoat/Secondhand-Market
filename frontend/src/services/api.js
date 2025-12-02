import axios from 'axios';

const API_BASE_URL = 'http://localhost:5001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// ===== Authentication =====
export const register = (userData) => api.post('/users/register', userData);
export const login = (credentials) => api.post('/users/login', credentials);
export const getUserProfile = (userId) => api.get(`/users/${userId}`);

// ===== Listings =====
export const getListings = (params) => api.get('/listings', { params });
export const getListingDetail = (listingId) => api.get(`/listings/${listingId}`);
export const createListing = (listingData) => api.post('/listings', listingData);

// ===== Transactions =====
export const placeBid = (bidData) => api.post('/bids', bidData);
export const acceptBid = (bidId) => api.put(`/bids/${bidId}/accept`);
export const createOrder = (orderData) => api.post('/orders', orderData);
export const getOrder = (orderId) => api.get(`/orders/${orderId}`);
export const getUserOrders = (userId, role = 'all') => 
  api.get(`/users/${userId}/orders`, { params: { role } });

// ===== Payments =====
export const createPayment = (paymentData) => api.post('/payments', paymentData);

// ===== Reviews =====
export const createReview = (reviewData) => api.post('/reviews', reviewData);
export const getUserReviews = (userId) => api.get(`/users/${userId}/reviews`);

// ===== Reports =====
export const createReport = (reportData) => api.post('/reports', reportData);

// ===== Favorites =====
export const addFavorite = (favoriteData) => api.post('/favorites', favoriteData);
export const removeFavorite = (favoriteId) => api.delete(`/favorites/${favoriteId}`);
export const getUserFavorites = (userId) => api.get(`/users/${userId}/favorites`);

// ===== Messages =====
export const sendMessage = (messageData) => api.post('/messages', messageData);
export const getUserMessages = (userId) => api.get(`/users/${userId}/messages`);
export const markMessageRead = (messageId) => api.put(`/messages/${messageId}/read`);

// ===== Other =====
export const getStatistics = () => api.get('/statistics');
export const getCategories = () => api.get('/categories');
export const getCampusLocations = () => api.get('/campus-locations');

export default api;

