import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, ScrollView, StyleSheet } from 'react-native';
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

  const handleChange = (key, value) => setForm({ ...form, [key]: value });

  const handleSignup = async () => {
    try {
      await register({ ...form, role: 'client' });
      Alert.alert('Success', 'Account created');
      navigation.navigate('Login');
    } catch (error) {
      Alert.alert('Error', 'Signup failed');
    }
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Signup</Text>
      <TextInput style={styles.input} placeholder="Username" onChangeText={(v) => handleChange('username', v)} />
      <TextInput style={styles.input} placeholder="Email" onChangeText={(v) => handleChange('email', v)} />
      <TextInput style={styles.input} placeholder="Password" onChangeText={(v) => handleChange('password', v)} secureTextEntry />
      <TextInput style={styles.input} placeholder="Business Name" onChangeText={(v) => handleChange('business_name', v)} />
      <TextInput style={styles.input} placeholder="Address" onChangeText={(v) => handleChange('address', v)} />
      <TextInput style={styles.input} placeholder="Contact" onChangeText={(v) => handleChange('contact', v)} />
      <TextInput style={styles.input} placeholder="NIC" onChangeText={(v) => handleChange('nic', v)} />
      <TextInput style={styles.input} placeholder="Payment Method" onChangeText={(v) => handleChange('payment_method', v)} />
      <Button title="Signup" onPress={handleSignup} />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 24, marginBottom: 20, textAlign: 'center' },
  input: { borderWidth: 1, padding: 10, marginBottom: 10, borderRadius: 5 },
});

export default SignupScreen;