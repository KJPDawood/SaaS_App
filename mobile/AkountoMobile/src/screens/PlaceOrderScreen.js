import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, Button, TextInput, Alert, StyleSheet } from 'react-native';
import { getItems, placeOrder } from '../services/api';

const PlaceOrderScreen = ({ navigation }) => {
  const [items, setItems] = useState([]);
  const [cart, setCart] = useState([]);

  useEffect(() => {
    const fetchItems = async () => {
      try {
        const response = await getItems();
        setItems(response.data);
      } catch (error) {
        console.error(error);
      }
    };
    fetchItems();
  }, []);

  const addToCart = (item) => {
    const existing = cart.find(c => c.item.id === item.id);
    if (existing) {
      setCart(cart.map(c => c.item.id === item.id ? { ...c, quantity: c.quantity + 1 } : c));
    } else {
      setCart([...cart, { item, quantity: 1 }]);
    }
  };

  const placeOrderHandler = async () => {
    try {
      const orderData = {
        items: cart.map(c => ({ item: c.item.id, quantity: c.quantity })),
        total: cart.reduce((sum, c) => sum + c.item.price * c.quantity, 0),
      };
      await placeOrder(orderData);
      Alert.alert('Success', 'Order placed');
      navigation.goBack();
    } catch (error) {
      Alert.alert('Error', 'Failed to place order');
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Place Order</Text>
      <FlatList
        data={items}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.item}>
            <Text>{item.name} - ${item.price}</Text>
            <Button title="Add to Cart" onPress={() => addToCart(item)} />
          </View>
        )}
      />
      <Text>Cart:</Text>
      {cart.map(c => <Text key={c.item.id}>{c.item.name} x {c.quantity}</Text>)}
      <Button title="Place Order" onPress={placeOrderHandler} />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 24, marginBottom: 20 },
  item: { padding: 10, borderBottomWidth: 1, borderBottomColor: '#ccc' },
});

export default PlaceOrderScreen;