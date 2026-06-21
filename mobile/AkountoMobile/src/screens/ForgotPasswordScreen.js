import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, ActivityIndicator } from 'react-native';
import { requestPasswordReset } from '../services/api';

const ForgotPasswordScreen = ({ navigation }) => {
  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);

  const handleResetRequest = async () => {
    if (!email) {
      Alert.alert('Error', 'Please enter your email address.');
      return;
    }

    setLoading(true);
    try {
      await requestPasswordReset(email);
      setLoading(false);
      Alert.alert(
        'Reset Request Sent',
        'If that email is registered, a password reset link will be sent.',
        [{ text: 'OK', onPress: () => navigation.navigate('Login') }]
      );
    } catch (error) {
      setLoading(false);
      const errorMsg = error.response?.data?.detail || error.message || 'Reset request failed';
      console.error('Reset Request Error:', errorMsg);
      Alert.alert('Error', errorMsg);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Forgot Password</Text>
      <Text style={styles.subtitle}>Enter your email to receive a reset link.</Text>

      <TextInput
        style={styles.input}
        placeholder="Email"
        keyboardType="email-address"
        autoCapitalize="none"
        value={email}
        onChangeText={setEmail}
        editable={!loading}
      />

      {loading ? (
        <ActivityIndicator size="large" color="#0066cc" />
      ) : (
        <Button title="Send Reset Email" onPress={handleResetRequest} color="#0066cc" />
      )}

      <View style={styles.bottomButtons}>
        <Button title="Back to Login" onPress={() => navigation.navigate('Login')} color="#999" />
        <Button title="Use Reset Token" onPress={() => navigation.navigate('ResetPassword')} color="#0066cc" />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', padding: 20, backgroundColor: '#f5f5f5' },
  title: { fontSize: 28, fontWeight: 'bold', marginBottom: 10, textAlign: 'center', color: '#0066cc' },
  subtitle: { fontSize: 14, marginBottom: 25, textAlign: 'center', color: '#666' },
  input: {
    borderWidth: 1,
    borderColor: '#ddd',
    backgroundColor: '#fff',
    borderRadius: 5,
    padding: 12,
    marginBottom: 20,
    fontSize: 16,
  },
  bottomButtons: { marginTop: 20, flexDirection: 'row', justifyContent: 'space-between' },
});

export default ForgotPasswordScreen;
