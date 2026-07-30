import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, TouchableOpacity } from 'react-native';
import { makePayment } from '../services/api';

const PaymentScreen = ({ route, navigation }) => {
  const { order } = route.params;
  const orderClient = typeof order.client === 'object'
    ? order.client
    : { id: order.client, username: order.client_name || `Client #${order.client}` };
  const orderVendor = typeof order.vendor === 'object'
    ? order.vendor
    : { id: order.vendor, username: order.vendor_name || `Vendor #${order.vendor}` };

  const [method, setMethod] = useState('cash');
  const [entry, setEntry] = useState('debit');
  const [amount, setAmount] = useState(order.total?.toString() || '');
  const [description, setDescription] = useState('Payment for order');
  const [chequeNumber, setChequeNumber] = useState('');
  const [bankName, setBankName] = useState('');
  const [loading, setLoading] = useState(false);

  const handlePayment = async () => {
    if (!amount || Number(amount) <= 0) {
      Alert.alert('Validation Error', 'Enter a valid payment amount.');
      return;
    }

    const paymentData = {
      who_paid: orderClient.id,
      client_vendor: orderVendor.id,
      amount: amount,
      method,
      entry,
      description,
      cheque_number: chequeNumber,
      bank_name: bankName,
    };

    if (method === 'cheque' && (!chequeNumber || !bankName)) {
      Alert.alert('Validation Error', 'Cheque number and bank name are required for cheque payments.');
      return;
    }

    setLoading(true);
    try {
      await makePayment(paymentData);
      Alert.alert('Success', 'Payment recorded successfully.', [
        { text: 'OK', onPress: () => navigation.popToTop() },
      ]);
    } catch (error) {
      const message = error.response?.data || error.message || 'Failed to record payment.';
      Alert.alert('Error', JSON.stringify(message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Record Payment</Text>
      <Text style={styles.label}>Order ID: #{order.id}</Text>
      <Text style={styles.label}>From: {orderClient.username}</Text>
      <Text style={styles.label}>To: {orderVendor.username}</Text>

      <Text style={styles.sectionTitle}>Payment Amount</Text>
      <TextInput
        style={styles.input}
        value={amount}
        onChangeText={setAmount}
        placeholder="Amount"
        keyboardType="numeric"
      />

      <Text style={styles.sectionTitle}>Payment Method</Text>
      <View style={styles.buttonGroup}>
        {['cash', 'online', 'cheque'].map((option) => (
          <TouchableOpacity
            key={option}
            style={[styles.optionButton, method === option && styles.optionButtonActive]}
            onPress={() => setMethod(option)}
          >
            <Text style={[styles.optionText, method === option && styles.optionTextActive]}>
              {option.charAt(0).toUpperCase() + option.slice(1)}
            </Text>
          </TouchableOpacity>
        ))}
      </View>

      <Text style={styles.sectionTitle}>Entry Type</Text>
      <View style={styles.buttonGroup}>
        {['debit', 'credit'].map((option) => (
          <TouchableOpacity
            key={option}
            style={[styles.optionButton, entry === option && styles.optionButtonActive]}
            onPress={() => setEntry(option)}
          >
            <Text style={[styles.optionText, entry === option && styles.optionTextActive]}>
              {option.charAt(0).toUpperCase() + option.slice(1)}
            </Text>
          </TouchableOpacity>
        ))}
      </View>

      <Text style={styles.sectionTitle}>Description</Text>
      <TextInput
        style={styles.input}
        value={description}
        onChangeText={setDescription}
        placeholder="Description"
      />

      {method === 'cheque' && (
        <>
          <Text style={styles.sectionTitle}>Cheque Number</Text>
          <TextInput
            style={styles.input}
            value={chequeNumber}
            onChangeText={setChequeNumber}
            placeholder="Cheque Number"
          />
          <Text style={styles.sectionTitle}>Bank Name</Text>
          <TextInput
            style={styles.input}
            value={bankName}
            onChangeText={setBankName}
            placeholder="Bank Name"
          />
        </>
      )}

      <Button
        title={loading ? 'Recording Payment...' : 'Record Payment'}
        onPress={handlePayment}
        disabled={loading}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: '#f5f5f5',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  label: {
    fontSize: 16,
    marginBottom: 10,
  },
  sectionTitle: {
    fontSize: 15,
    fontWeight: 'bold',
    marginTop: 15,
    marginBottom: 8,
  },
  input: {
    height: 45,
    backgroundColor: 'white',
    borderRadius: 8,
    paddingHorizontal: 10,
    marginBottom: 12,
    borderWidth: 1,
    borderColor: '#ddd',
  },
  buttonGroup: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 12,
  },
  optionButton: {
    flex: 1,
    paddingVertical: 12,
    marginHorizontal: 4,
    backgroundColor: 'white',
    borderRadius: 8,
    borderWidth: 1,
    borderColor: '#ddd',
    alignItems: 'center',
  },
  optionButtonActive: {
    backgroundColor: '#0066cc',
    borderColor: '#0066cc',
  },
  optionText: {
    fontSize: 14,
    color: '#333',
    fontWeight: '500',
  },
  optionTextActive: {
    color: 'white',
  },
  picker: {
    backgroundColor: 'white',
    marginBottom: 12,
  },
});

export default PaymentScreen;
