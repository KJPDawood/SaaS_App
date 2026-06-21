import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, ActivityIndicator } from 'react-native';
import { confirmPasswordReset } from '../services/api';

const ResetPasswordScreen = ({ navigation }) => {
  const [uid, setUid] = useState('');
  const [token, setToken] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [loading, setLoading] = useState(false);

  const handleConfirmReset = async () => {
    if (!uid || !token || !newPassword) {
      Alert.alert('Error', 'UID, token, and new password are required.');
      return;
    }

    setLoading(true);
    try {
      await confirmPasswordReset(uid, token, newPassword);
      setLoading(false);
      Alert.alert('Success', 'Password has been reset.', [
        { text: 'OK', onPress: () => navigation.navigate('Login') }
      ]);
    } catch (error) {
      setLoading(false);
      const errorMsg = error.response?.data?.detail || error.message || 'Reset failed';
      console.error('Confirm Reset Error:', errorMsg);
      Alert.alert('Error', errorMsg);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Reset Password</Text>
      <Text style={styles.subtitle}>Enter the UID and token from your email reset link.</Text>

      <TextInput
        style={styles.input}
        placeholder="UID"
        autoCapitalize="none"
        value={uid}
        onChangeText={setUid}
        editable={!loading}
      />
      <TextInput
        style={styles.input}
        placeholder="Token"
        autoCapitalize="none"
        value={token}
        onChangeText={setToken}
        editable={!loading}
      />
      <TextInput
        style={styles.input}
        placeholder="New Password"
        secureTextEntry
        value={newPassword}
        onChangeText={setNewPassword}
        editable={!loading}
      />

      {loading ? (
        <ActivityIndicator size="large" color="#0066cc" />
      ) : (
        <Button title="Reset Password" onPress={handleConfirmReset} color="#0066cc" />
      )}

      <View style={styles.bottomButtons}>
        <Button title="Back to Login" onPress={() => navigation.navigate('Login')} color="#999" />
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
    marginBottom: 15,
    fontSize: 16,
  },
  bottomButtons: { marginTop: 20, flexDirection: 'row', justifyContent: 'flex-start' },
});

export default ResetPasswordScreen;
