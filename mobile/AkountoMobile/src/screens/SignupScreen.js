import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, ScrollView, StyleSheet, ActivityIndicator } from 'react-native';
import { register } from '../services/api';

const SignupScreen = ({ navigation }) => {
  const [form, setForm] = useState({
    username: '',
    email: '',
    password: '',
    business_name: '',
    address: '',
    contact: '',
    nic: '',
    payment_method: '',
  });
  const [loading, setLoading] = useState(false);

  const handleChange = (key, value) => setForm({ ...form, [key]: value });

  const handleSignup = async () => {
    if (!form.username || !form.email || !form.password) {
      Alert.alert('Error', 'Username, email, and password are required');
      return;
    }

    setLoading(true);
    try {
      await register({ ...form, role: 'client' });
      setLoading(false);
      Alert.alert(
        'Success',
        'Account created! Please check your email to verify your account before logging in.', [
          { text: 'OK', onPress: () => navigation.navigate('Login') }
        ]
      );
    } catch (error) {
      setLoading(false);
      const errorMsg = error.response?.data?.detail || error.message || 'Signup failed';
      console.error('Signup Error:', errorMsg);
      Alert.alert('Signup Failed', errorMsg);
    }
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Create Account</Text>
      <Text style={styles.subtitle}>Register as a Client</Text>
      
      <TextInput style={styles.input} placeholder="Username" onChangeText={(v) => handleChange('username', v)} editable={!loading} />
      <TextInput style={styles.input} placeholder="Email" onChangeText={(v) => handleChange('email', v)} keyboardType="email-address" editable={!loading} />
      <TextInput style={styles.input} placeholder="Password" onChangeText={(v) => handleChange('password', v)} secureTextEntry editable={!loading} />
      <TextInput style={styles.input} placeholder="Business Name" onChangeText={(v) => handleChange('business_name', v)} editable={!loading} />
      <TextInput style={styles.input} placeholder="Address" onChangeText={(v) => handleChange('address', v)} editable={!loading} />
      <TextInput style={styles.input} placeholder="Contact" onChangeText={(v) => handleChange('contact', v)} keyboardType="phone-pad" editable={!loading} />
      <TextInput style={styles.input} placeholder="NIC" onChangeText={(v) => handleChange('nic', v)} editable={!loading} />
      <TextInput style={styles.input} placeholder="Payment Method" onChangeText={(v) => handleChange('payment_method', v)} editable={!loading} />
      
      {loading ? (
        <ActivityIndicator size="large" color="#0000ff" />
      ) : (
        <>
          <Button title="Create Account" onPress={handleSignup} />
          <Button title="Back to Login" onPress={() => navigation.navigate('Login')} color="#999" />
        </>
      )}
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 28, fontWeight: 'bold', marginBottom: 5, textAlign: 'center', marginTop: 20 },
  subtitle: { fontSize: 14, marginBottom: 25, textAlign: 'center', color: '#666' },
  input: { borderWidth: 1, padding: 12, marginBottom: 12, borderRadius: 5, borderColor: '#ddd' },
});

export default SignupScreen;