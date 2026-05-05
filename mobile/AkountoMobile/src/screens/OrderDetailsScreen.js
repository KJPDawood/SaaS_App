import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

const OrderDetailsScreen = ({ route }) => {
  const { order } = route.params;

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Order Details</Text>
      <Text>Order ID: {order.id}</Text>
      <Text>Total: ${order.total}</Text>
      <Text>Status: {order.status || 'Pending'}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 24, marginBottom: 20 },
});

export default OrderDetailsScreen;