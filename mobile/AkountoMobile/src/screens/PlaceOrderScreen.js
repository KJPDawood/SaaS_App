import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, Button, TextInput, Alert, StyleSheet, ActivityIndicator, ScrollView } from 'react-native';
import { getItems, placeOrder, normalizeListResponse } from '../services/api';

const PlaceOrderScreen = ({ navigation }) => {
  const [items, setItems] = useState([]);
  const [cart, setCart] = useState([]);
  const [loading, setLoading] = useState(true);
  const [placing, setPlacing] = useState(false);

  useEffect(() => {
    const fetchItems = async () => {
      try {
        const response = await getItems();
        setItems(normalizeListResponse(response.data));
      } catch (error) {
        console.error(error);
        Alert.alert('Error', 'Failed to load items');
      } finally {
        setLoading(false);
      }
    };
    fetchItems();
  }, []);

  const addToCart = (item) => {
    const existing = cart.find(c => c.item.id === item.id);
    if (existing) {
      setCart(cart.map(c => 
        c.item.id === item.id ? { ...c, quantity: c.quantity + 1 } : c
      ));
    } else {
      setCart([...cart, { item, quantity: 1 }]);
    }
  };

  const removeFromCart = (itemId) => {
    setCart(cart.filter(c => c.item.id !== itemId));
  };

  const updateQuantity = (itemId, quantity) => {
    if (quantity <= 0) {
      removeFromCart(itemId);
    } else {
      setCart(cart.map(c =>
        c.item.id === itemId ? { ...c, quantity } : c
      ));
    }
  };

  const getTotalPrice = () => {
    return cart.reduce((sum, c) => sum + c.item.price * c.quantity, 0).toFixed(2);
  };

  const placeOrderHandler = async () => {
    if (cart.length === 0) {
      Alert.alert('Error', 'Please add items to your cart');
      return;
    }

    setPlacing(true);
    try {
      const orderData = {
        items: cart.map(c => ({ item: c.item.id, quantity: c.quantity })),
        total: parseFloat(getTotalPrice()),
      };
      await placeOrder(orderData);
      setPlacing(false);
      Alert.alert('Success', 'Order placed successfully', [
        { text: 'OK', onPress: () => navigation.goBack() }
      ]);
    } catch (error) {
      setPlacing(false);
      const errorMsg = error.response?.data?.detail || error.message || 'Failed to place order';
      Alert.alert('Error', errorMsg);
    }
  };

  if (loading) {
    return (
      <View style={[styles.container, styles.centerContent]}>
        <ActivityIndicator size="large" color="#0000ff" />
      </View>
    );
  }

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Place Order</Text>

      <Text style={styles.sectionTitle}>Available Items</Text>
      <FlatList
        scrollEnabled={false}
        data={items}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.itemCard}>
            <Text style={styles.itemName}>{item.name}</Text>
            <Text style={styles.itemPrice}>${item.price}</Text>
            <Text style={styles.itemStock}>Stock: {item.stock}</Text>
            <Button title="Add to Cart" onPress={() => addToCart(item)} color="#28a745" />
          </View>
        )}
      />

      <Text style={styles.sectionTitle}>Shopping Cart</Text>
      {cart.length === 0 ? (
        <Text style={styles.emptyText}>Cart is empty</Text>
      ) : (
        <>
          {cart.map(c => (
            <View key={c.item.id} style={styles.cartItem}>
              <View style={styles.cartItemInfo}>
                <Text style={styles.cartItemName}>{c.item.name}</Text>
                <Text style={styles.cartItemPrice}>${c.item.price}</Text>
              </View>
              <View style={styles.quantityContainer}>
                <Button
                  title="-"
                  onPress={() => updateQuantity(c.item.id, c.quantity - 1)}
                  color="#dc3545"
                />
                <Text style={styles.quantityText}>{c.quantity}</Text>
                <Button
                  title="+"
                  onPress={() => updateQuantity(c.item.id, c.quantity + 1)}
                  color="#28a745"
                />
              </View>
              <Text style={styles.cartItemTotal}>${(c.item.price * c.quantity).toFixed(2)}</Text>
            </View>
          ))}

          <View style={styles.totalContainer}>
            <Text style={styles.totalLabel}>Total:</Text>
            <Text style={styles.totalPrice}>${getTotalPrice()}</Text>
          </View>

          <Button
            title={placing ? "Placing Order..." : "Place Order"}
            onPress={placeOrderHandler}
            disabled={placing}
            color="#0066cc"
          />
        </>
      )}
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  centerContent: { justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
  sectionTitle: { fontSize: 18, fontWeight: 'bold', marginTop: 20, marginBottom: 10, color: '#333' },
  itemCard: { padding: 12, marginBottom: 10, backgroundColor: 'white', borderRadius: 8, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.2, shadowRadius: 1.41, elevation: 2 },
  itemName: { fontSize: 16, fontWeight: 'bold', marginBottom: 5 },
  itemPrice: { fontSize: 14, color: '#28a745', fontWeight: 'bold', marginBottom: 3 },
  itemStock: { fontSize: 12, color: '#666', marginBottom: 8 },
  emptyText: { padding: 15, textAlign: 'center', color: '#999' },
  cartItem: { padding: 12, marginBottom: 8, backgroundColor: 'white', borderRadius: 8, flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  cartItemInfo: { flex: 1 },
  cartItemName: { fontSize: 14, fontWeight: 'bold' },
  cartItemPrice: { fontSize: 12, color: '#666' },
  quantityContainer: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  quantityText: { fontSize: 14, fontWeight: 'bold', minWidth: 30, textAlign: 'center' },
  cartItemTotal: { fontSize: 14, fontWeight: 'bold', color: '#28a745', minWidth: 60, textAlign: 'right' },
  totalContainer: { padding: 15, marginVertical: 15, backgroundColor: 'white', borderRadius: 8, flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
  totalLabel: { fontSize: 16, fontWeight: 'bold' },
  totalPrice: { fontSize: 18, fontWeight: 'bold', color: '#0066cc' },
});

export default PlaceOrderScreen;