import React, { useState } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, ActivityIndicator, TouchableOpacity } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { login } from '../services/api';

const LoginScreen = ({ navigation }) => {
  const [username, setUsername] = useState('admin');
  const [password, setPassword] = useState('admin123');
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    if (!username || !password) {
      Alert.alert('Error', 'Please enter username and password');
      return;
    }

    setLoading(true);
    try {
      console.log('Attempting login with:', { username, password });
      const response = await login(username, password);
      console.log('Full Response:', response.data);
      
      const token = response.data.access || response.data.token;
      if (!token) {
        throw new Error('No access token in response');
      }
      
      await AsyncStorage.setItem('token', token);
      console.log('Token saved successfully');
      setLoading(false);
      navigation.navigate('Home');
    } catch (error) {
      setLoading(false);
      console.error('Login Error Details:', {
        message: error.message,
        status: error.response?.status,
        data: error.response?.data,
        url: error.config?.url,
      });
      
      const errorMsg = 
        error.response?.data?.detail || 
        error.response?.data?.non_field_errors?.[0] ||
        error.response?.data?.error ||
        error.message || 
        'Login failed';
      
      Alert.alert('Login Failed', errorMsg);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Akounto</Text>
      <Text style={styles.subtitle}>Client Login</Text>
      
      <TextInput
        style={styles.input}
        placeholder="Username"
        value={username}
        onChangeText={setUsername}
        editable={!loading}
        autoCapitalize="none"
      />
      
      <View style={styles.passwordContainer}>
        <TextInput
          style={styles.passwordInput}
          placeholder="Password"
          value={password}
          onChangeText={setPassword}
          secureTextEntry={!showPassword}
          editable={!loading}
          autoCapitalize="none"
        />
        <TouchableOpacity 
          style={styles.eyeButton}
          onPress={() => setShowPassword(!showPassword)}
        >
          <Text style={styles.eyeText}>{showPassword ? '👁️' : '👁️‍🗨️'}</Text>
        </TouchableOpacity>
      </View>
      
      {loading ? (
        <ActivityIndicator size="large" color="#0000ff" style={styles.loader} />
      ) : (
        <>
          <Button title="Login" onPress={handleLogin} color="#0066cc" />
          <Text style={styles.divider}>OR</Text>
          <Button title="Create Account" onPress={() => navigation.navigate('Signup')} color="#0066cc" />
          <Button title="Forgot Password?" onPress={() => navigation.navigate('ForgotPassword')} color="#999" />
        </>
      )}
      
      <TouchableOpacity 
        style={styles.settingsButton}
        onPress={() => navigation.navigate('Settings')}
      >
        <Text style={styles.settingsText}>⚙️ Configure API Server</Text>
      </TouchableOpacity>
      
      <Text style={styles.note}>Demo: admin / admin123</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', padding: 20, backgroundColor: '#f5f5f5' },
  title: { fontSize: 32, fontWeight: 'bold', marginBottom: 10, textAlign: 'center', color: '#0066cc' },
  subtitle: { fontSize: 16, marginBottom: 30, textAlign: 'center', color: '#666' },
  input: { 
    borderWidth: 1, 
    padding: 12, 
    marginBottom: 15, 
    borderRadius: 5, 
    borderColor: '#ddd',
    backgroundColor: '#fff',
    fontSize: 16,
  },
  passwordContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    borderWidth: 1,
    borderColor: '#ddd',
    borderRadius: 5,
    marginBottom: 15,
    backgroundColor: '#fff',
  },
  passwordInput: {
    flex: 1,
    padding: 12,
    fontSize: 16,
  },
  eyeButton: {
    paddingRight: 10,
  },
  eyeText: {
    fontSize: 18,
  },
  loader: { marginVertical: 20 },
  divider: { textAlign: 'center', marginVertical: 15, color: '#999', fontSize: 14 },
  settingsButton: {
    marginTop: 20,
    padding: 12,
    backgroundColor: '#f0f0f0',
    borderRadius: 5,
    borderWidth: 1,
    borderColor: '#ddd',
  },
  settingsText: {
    textAlign: 'center',
    color: '#0066cc',
    fontSize: 14,
    fontWeight: '500',
  },
  note: { marginTop: 20, textAlign: 'center', fontSize: 12, color: '#999' },
});

export default LoginScreen;