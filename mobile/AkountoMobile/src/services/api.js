import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

// Default API URL - will be overridden by stored value
let API_BASE_URL = 'http://192.168.0.102:8000/api/';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// Update API URL dynamically
export const setApiUrl = async (url) => {
  API_BASE_URL = url.endsWith('/') ? url : url + '/';
  api.defaults.baseURL = API_BASE_URL;
  await AsyncStorage.setItem('apiUrl', API_BASE_URL);
  console.log('API URL updated to:', API_BASE_URL);
};

// Get current API URL
export const getApiUrl = () => API_BASE_URL;

// Initialize API URL from storage
export const initializeApiUrl = async () => {
  try {
    const storedUrl = await AsyncStorage.getItem('apiUrl');
    if (storedUrl) {
      setApiUrl(storedUrl);
    }
  } catch (error) {
    console.error('Error initializing API URL:', error);
  }
};

// Add token to requests if available
api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Better error handling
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

export const login = (username, password) => {
  console.log('Login URL:', API_BASE_URL + 'token/');
  return api.post('token/', { username, password })
    .catch(error => {
      console.error('Login API Error:', error.message);
      console.error('Response:', error.response?.data);
      throw error;
    });
};

export const register = (data) => {
  return api.post('register/', data)
    .catch(error => {
      console.error('Register API Error:', error.message);
      console.error('Response:', error.response?.data);
      throw error;
    });
};

export const getItems = () => api.get('items/');

export const placeOrder = (data) => api.post('sales/', data);

export const getOrders = () => api.get('sales/');

export const getLedger = () => api.get('payments/');

export default api;