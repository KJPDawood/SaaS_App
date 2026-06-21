import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

// Default API URL - will be overridden by stored value
let API_BASE_URL = 'http://192.168.0.102:8000/api/';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export const setApiUrl = async (url) => {
  API_BASE_URL = url.endsWith('/') ? url : url + '/';
  api.defaults.baseURL = API_BASE_URL;
  await AsyncStorage.setItem('apiUrl', API_BASE_URL);
  console.log('API URL updated to:', API_BASE_URL);
};

export const getApiUrl = () => API_BASE_URL;

export const initializeApiUrl = async () => {
  try {
    const storedUrl = await AsyncStorage.getItem('apiUrl');
    if (storedUrl) {
      API_BASE_URL = storedUrl;
      api.defaults.baseURL = API_BASE_URL;
    }
  } catch (error) {
    console.error('Error initializing API URL:', error);
  }
};

api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

const normalizeListResponse = (data) => {
  if (Array.isArray(data)) return data;
  if (data && Array.isArray(data.results)) return data.results;
  return data;
};

api.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', {
      url: error.config?.url,
      baseURL: error.config?.baseURL,
      method: error.config?.method,
      status: error.response?.status,
      message: error.message,
      data: error.response?.data,
    });
    return Promise.reject(error);
  }
);

export { normalizeListResponse };

// ==================== AUTHENTICATION ====================

export const login = (username, password) => {
  console.log('Login URL:', API_BASE_URL + 'token/');
  return api.post('token/', { username, password });
};

export const register = (data) => {
  return api.post('register/', data);
};

export const logout = async () => {
  await AsyncStorage.removeItem('token');
  return Promise.resolve();
};

// ==================== ITEMS / PRODUCTS ====================

export const getItems = () => api.get('items/');

export const getItemById = (itemId) => api.get(`items/${itemId}/`);

export const searchItems = (query) => api.get('items/', { params: { search: query } });

// ==================== SALES / ORDERS ====================

export const getOrders = () => api.get('sales/');

export const getOrderById = (orderId) => api.get(`sales/${orderId}/`);

export const placeOrder = (data) => api.post('sales/', data);

export const updateOrder = (orderId, data) => api.put(`sales/${orderId}/`, data);

export const cancelOrder = (orderId) => api.delete(`sales/${orderId}/`);

// ==================== PAYMENTS / LEDGER ====================

export const getLedger = () => api.get('payments/');

export const getPaymentById = (paymentId) => api.get(`payments/${paymentId}/`);

export const makePayment = (data) => api.post('payments/', data);

export const getItemLedger = () => api.get('item-ledger/');

// ==================== STOCK REQUESTS ====================

export const requestStock = (data) => {
  // If stock requests have a dedicated endpoint
  return api.post('stock-requests/', data);
};

export const getStockRequests = () => {
  return api.get('stock-requests/');
};

export const getStockRequestById = (requestId) => {
  return api.get(`stock-requests/${requestId}/`);
};

// ==================== NOTIFICATIONS ====================

export const getNotifications = () => {
  return api.get('notifications/');
};

export const markNotificationAsRead = (notificationId) => {
  return api.put(`notifications/${notificationId}/`, { is_read: true });
};

export const deleteNotification = (notificationId) => {
  return api.delete(`notifications/${notificationId}/`);
};

// ==================== USER PROFILE ====================

export const getProfile = () => {
  return api.get('user-management/profile/');
};

export const updateProfile = (data) => {
  return api.put('user-management/profile/', data);
};

export const changePassword = (oldPassword, newPassword) => {
  return api.post('user-management/change-password/', {
    old_password: oldPassword,
    new_password: newPassword,
  });
};

export const requestPasswordReset = (email) => {
  return api.post('auth/password-reset/', { email });
};

export const confirmPasswordReset = (uid, token, newPassword) => {
  return api.post('auth/password-reset-confirm/', {
    uid,
    token,
    new_password: newPassword,
  });
};

export const verifyEmail = (uid, token) => {
  return api.get(`auth/email-verify/${uid}/${token}/`);
};

export const resendVerificationEmail = (email) => {
  return api.post('auth/email-resend/', { email });
};

// ==================== PURCHASE / VENDOR ENDPOINTS ====================

export const getPurchases = () => {
  return api.get('purchases/');
};

export const getPurchaseById = (purchaseId) => {
  return api.get(`purchases/${purchaseId}/`);
};

export const createPurchase = (data) => {
  return api.post('purchases/', data);
};

// ==================== REPORTS (Admin Only) ====================

export const getSalesReport = (params = {}) => {
  return api.get('reports/sales/', { params });
};

export const getPurchaseReport = (params = {}) => {
  return api.get('reports/purchases/', { params });
};

export const getPaymentReport = (params = {}) => {
  return api.get('reports/payments/', { params });
};

export const getProfitLossReport = (params = {}) => {
  return api.get('reports/profit-loss/', { params });
};

export const getVendorPerformanceReport = (params = {}) => {
  return api.get('reports/vendor-performance/', { params });
};

// ==================== UTILITIES ====================

export const getStatus = () => {
  return api.get('status/');
};

export default api;