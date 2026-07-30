import React from 'react';
import { View, Text, StyleSheet, ScrollView, Button, Alert } from 'react-native';

const OrderDetailsScreen = ({ route, navigation }) => {
  const { order } = route.params;

  const handleCancelOrder = () => {
    Alert.alert(
      'Cancel Order',
      'Are you sure you want to cancel this order?',
      [
        { text: 'No', style: 'cancel' },
        { text: 'Yes', onPress: () => {
          Alert.alert('Success', 'Order cancelled');
          navigation.goBack();
        }},
      ]
    );
  };

  const getStatusColor = (status) => {
    switch(status) {
      case 'completed':
        return '#28a745';
      case 'pending':
        return '#ffc107';
      case 'cancelled':
        return '#dc3545';
      default:
        return '#6c757d';
    }
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Order Details</Text>

      <View style={styles.detailsCard}>
        <View style={styles.row}>
          <Text style={styles.label}>Order ID:</Text>
          <Text style={styles.value}>#{order.id}</Text>
        </View>

        {order.client_name && (
          <View style={styles.row}>
            <Text style={styles.label}>Client:</Text>
            <Text style={styles.value}>{order.client_name}</Text>
          </View>
        )}

        {order.vendor_name && (
          <View style={styles.row}>
            <Text style={styles.label}>Vendor:</Text>
            <Text style={styles.value}>{order.vendor_name}</Text>
          </View>
        )}


        <View style={styles.row}>
          <Text style={styles.label}>Total Amount:</Text>
          <Text style={[styles.value, styles.priceText]}>${order.total}</Text>
        </View>

        <View style={styles.row}>
          <Text style={styles.label}>Order Date:</Text>
          <Text style={styles.value}>
            {order.date ? new Date(order.date).toLocaleDateString() : 'N/A'}
          </Text>
        </View>

        {order.notes && (
          <View style={styles.row}>
            <Text style={styles.label}>Notes:</Text>
            <Text style={styles.value}>{order.notes}</Text>
          </View>
        )}
      </View>

      {order.items && order.items.length > 0 && (
        <>
          <Text style={styles.sectionTitle}>Items in Order</Text>
          {order.items.map((item, index) => (
            <View key={index} style={styles.itemCard}>
              <View style={styles.itemRow}>
                <Text style={styles.itemName}>{item.name}</Text>
                <Text style={styles.itemPrice}>${item.price}</Text>
              </View>
              <View style={styles.itemRow}>
                <Text style={styles.itemLabel}>Quantity: {item.quantity}</Text>
                <Text style={styles.itemSubtotal}>${(item.price * item.quantity).toFixed(2)}</Text>
              </View>
            </View>
          ))}
        </>
      )}

      {order.status !== 'completed' && order.status !== 'cancelled' && (
        <View style={styles.buttonContainer}>
          <Button
            title="Cancel Order"
            onPress={handleCancelOrder}
            color="#dc3545"
          />
        </View>
      )}

      {order.status !== 'completed' && order.status !== 'cancelled' && (
        <View style={styles.buttonContainer}>
          <Button
            title="Record Payment"
            onPress={() => navigation.navigate('Payment', { order })}
            color="#28a745"
          />
        </View>
      )}

      <Button
        title="Back to Orders"
        onPress={() => navigation.goBack()}
        color="#6c757d"
      />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  title: { fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
  detailsCard: { backgroundColor: 'white', padding: 15, borderRadius: 8, marginBottom: 15, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.2, shadowRadius: 1.41, elevation: 2 },
  row: { marginBottom: 12, paddingBottom: 12, borderBottomWidth: 1, borderBottomColor: '#eee' },
  label: { fontSize: 12, color: '#666', fontWeight: '500', marginBottom: 3 },
  value: { fontSize: 16, fontWeight: 'bold', color: '#333' },
  priceText: { color: '#28a745', fontSize: 18 },
  sectionTitle: { fontSize: 16, fontWeight: 'bold', marginTop: 15, marginBottom: 10, color: '#333' },
  itemCard: { backgroundColor: 'white', padding: 12, borderRadius: 8, marginBottom: 8, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.2, shadowRadius: 1.41, elevation: 2 },
  itemRow: { flexDirection: 'row', justifyContent: 'space-between', marginBottom: 5 },
  itemName: { fontSize: 14, fontWeight: 'bold', flex: 1 },
  itemPrice: { fontSize: 14, fontWeight: 'bold', color: '#28a745' },
  itemLabel: { fontSize: 12, color: '#666' },
  itemSubtotal: { fontSize: 13, fontWeight: 'bold', color: '#333' },
  buttonContainer: { marginTop: 15, marginBottom: 10 },
});

export default OrderDetailsScreen;