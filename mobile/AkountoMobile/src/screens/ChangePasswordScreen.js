import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, ActivityIndicator } from 'react-native';
import { changePassword } from '../services/api';

const ChangePasswordScreen = ({ navigation }) => {
  const [oldPassword, setOldPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!oldPassword || !newPassword) {
      Alert.alert('Error', 'Please enter both current and new passwords.');
      return;
    }

    setLoading(true);
    try {
      await changePassword(oldPassword, newPassword);
      Alert.alert('Success', 'Password changed successfully.', [{ text: 'OK', onPress: () => navigation.goBack() }]);
    } catch (error) {
      console.error('Change password error:', error);
      const message = error.response?.data?.detail || error.response?.data?.new_password?.[0] || error.message || 'Unable to change password.';
      Alert.alert('Error', message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Change Password</Text>
      <Text style={styles.subtitle}>Enter your current password and a new password.</Text>

      <TextInput
        style={styles.input}
        placeholder="Current Password"
        secureTextEntry
        value={oldPassword}
        onChangeText={setOldPassword}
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
        <ActivityIndicator size="large" color="#0066cc" style={styles.loader} />
      ) : (
        <Button title="Save Password" onPress={handleSubmit} color="#0066cc" />
      )}

      <View style={styles.spacer} />
      <Button title="Back" onPress={() => navigation.goBack()} color="#999" />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  title: { fontSize: 26, fontWeight: 'bold', marginBottom: 5, color: '#0066cc' },
  subtitle: { fontSize: 14, marginBottom: 20, color: '#666' },
  input: { borderWidth: 1, borderColor: '#ddd', borderRadius: 6, backgroundColor: '#fff', padding: 12, marginBottom: 15, fontSize: 16 },
  loader: { marginVertical: 20 },
  spacer: { height: 10 },
});

export default ChangePasswordScreen;
