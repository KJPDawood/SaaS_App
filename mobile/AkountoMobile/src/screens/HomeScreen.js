import React, { useCallback, useState } from 'react';
import { View, Text, FlatList, Button, StyleSheet, Alert, ActivityIndicator, RefreshControl } from 'react-native';
import { useFocusEffect } from '@react-navigation/native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { getOrders, normalizeListResponse } from '../services/api';

const HomeScreen = ({ navigation }) => {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const fetchOrders = useCallback(async () => {
    try {
      const response = await getOrders();
      setOrders(normalizeListResponse(response.data));
    } catch (error) {
      console.error('Error fetching orders:', error);
      Alert.alert('Error', 'Failed to load orders');
    } finally {
      setLoading(false);
    }
  }, []);

  const onRefresh = async () => {
    setRefreshing(true);
    await fetchOrders();
    setRefreshing(false);
  };

  useFocusEffect(
    useCallback(() => {
      fetchOrders();
    }, [fetchOrders])
  );

  const handleLogout = async () => {
    Alert.alert('Logout', 'Are you sure you want to logout?', [
      { text: 'Cancel', style: 'cancel' },
      {
        text: 'Logout',
        onPress: async () => {
          await AsyncStorage.removeItem('token');
          navigation.reset({
            index: 0,
            routes: [{ name: 'Login' }],
          });
        },
      },
    ]);
  };

  if (loading) {
    return (
      <View style={[styles.container, styles.centerContent]}>
        <ActivityIndicator size="large" color="#0000ff" />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>My Orders</Text>
      
      {orders.length === 0 ? (
        <View style={styles.emptyContainer}>
          <Text style={styles.emptyText}>No orders yet</Text>
          <Button title="Place Your First Order" onPress={() => navigation.navigate('PlaceOrder')} />
        </View>
      ) : (
        <FlatList
          data={orders}
          keyExtractor={(item) => item.id.toString()}
          renderItem={({ item }) => (
            <View style={styles.item}>
              <Text style={styles.orderTitle}>Order #{item.id}</Text>
              {item.client_name && <Text>Client: {item.client_name}</Text>}
              {item.vendor_name && <Text>Vendor: {item.vendor_name}</Text>}
              <Text>Total: ${item.total}</Text>
              <Text>Status: {item.status || 'Pending'}</Text>
              <Button
                title="View Details"
                onPress={() => navigation.navigate('OrderDetails', { order: item })}
                color="#0066cc"
              />
            </View>
          )}
          refreshControl={
            <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
          }
        />
      )}

      <View style={styles.navigationButtons}>
        <Button
          title="Place Order"
          onPress={() => navigation.navigate('PlaceOrder')}
          color="#28a745"
        />
        <Button
          title="Stock Request"
          onPress={() => navigation.navigate('StockRequest')}
          color="#17a2b8"
        />
        <Button
          title="Payments"
          onPress={() => navigation.navigate('Ledger')}
          color="#ffc107"
        />
        <Button
          title="Notifications"
          onPress={() => navigation.navigate('Notifications')}
          color="#6c757d"
        />
        <Button
          title="Settings"
          onPress={() => navigation.navigate('Settings')}
          color="#007bff"
        />
        <Button title="Logout" onPress={handleLogout} color="red" />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  centerContent: { justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 24, marginBottom: 20, fontWeight: 'bold' },
  item: { padding: 15, marginBottom: 10, backgroundColor: 'white', borderRadius: 8, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.2, shadowRadius: 1.41, elevation: 2 },
  orderTitle: { fontSize: 16, fontWeight: 'bold', marginBottom: 5 },
  navigationButtons: { marginTop: 15, gap: 8 },
  emptyContainer: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  emptyText: { fontSize: 16, color: '#999', marginBottom: 20 },
});

export default HomeScreen;