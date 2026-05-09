import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, Button, StyleSheet, Alert } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { getOrders } from '../services/api';

const HomeScreen = ({ navigation }) => {
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    const fetchOrders = async () => {
      try {
        const response = await getOrders();
        setOrders(response.data);
      } catch (error) {
        console.error(error);
      }
    };
    fetchOrders();
  }, []);

  const handleLogout = async () => {
    await AsyncStorage.removeItem('token');
    navigation.navigate('Login');
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>My Orders</Text>
      <FlatList
        data={orders}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.item}>
            <Text>Order #{item.id}</Text>
            <Text>Total: ${item.total}</Text>
            <Button title="View Details" onPress={() => navigation.navigate('OrderDetails', { order: item })} />
          </View>
        )}
      />
      <Button title="Place Order" onPress={() => navigation.navigate('PlaceOrder')} />
      <Button title="Stock Request" onPress={() => navigation.navigate('StockRequest')} />
      <Button title="Ledger" onPress={() => navigation.navigate('Ledger')} />
      <Button title="Notifications" onPress={() => navigation.navigate('Notifications')} />
      <Button title="Settings" onPress={() => navigation.navigate('Settings')} />
      <Button title="Logout" onPress={handleLogout} color="red" />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 24, marginBottom: 20 },
  item: { padding: 10, borderBottomWidth: 1, borderBottomColor: '#ccc' },
});

export default HomeScreen;