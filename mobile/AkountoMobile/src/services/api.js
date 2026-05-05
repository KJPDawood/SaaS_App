import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE_URL = 'http://127.0.0.1:8000/api/'; // Change to your PC's IP address for mobile testing, e.g., 'http://192.168.1.100:8000/api/'

const api = axios.create({
  baseURL: API_BASE_URL,
});

// Add token to requests if available
api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const login = (username, password) => api.post('token/', { username, password });

export const register = (data) => api.post('register/', data);

export const getItems = () => api.get('items/');

export const placeOrder = (data) => api.post('sales/', data); // Assuming sales API for placing orders

export const getOrders = () => api.get('sales/'); // Assuming sales are orders for client

export const getLedger = () => api.get('payments/'); // Assuming payments for ledger

export default api;