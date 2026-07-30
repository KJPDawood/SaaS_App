import React, { useState, useEffect } from 'react';
import { View, Text, TextInput, Button, Alert, StyleSheet, ScrollView, TouchableOpacity } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { getApiUrl, setApiUrl, initializeApiUrl } from '../services/api';

const normalizeSettingsUrl = (url) => {
  if (!url) return url;
  const trimmed = url.trim();
  return trimmed.endsWith('/') ? trimmed : `${trimmed}/`;
};

const fetchWithTimeout = async (resource, options = {}) => {
  const { timeout = 5000, ...rest } = options;
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeout);

  try {
    const response = await fetch(resource, { ...rest, signal: controller.signal });
    return response;
  } finally {
    clearTimeout(timer);
  }
};

const SettingsScreen = ({ navigation }) => {
  const [apiUrl, setLocalApiUrl] = useState('');
  const [testStatus, setTestStatus] = useState('');
  const [testing, setTesting] = useState(false);

  useEffect(() => {
    const loadUrl = async () => {
      await initializeApiUrl();
      const currentUrl = getApiUrl();
      setLocalApiUrl(normalizeSettingsUrl(currentUrl || 'http://10.0.2.2:8000/api/'));
    };
    loadUrl();
  }, []);

  const handleSaveUrl = async () => {
    const normalizedUrl = normalizeSettingsUrl(apiUrl);
    if (!normalizedUrl || !normalizedUrl.startsWith('http')) {
      Alert.alert('Error', 'Please enter a valid URL (e.g., http://192.168.1.100:8000/api/)');
      return;
    }
    await setApiUrl(normalizedUrl);
    setLocalApiUrl(normalizedUrl);
    Alert.alert('Success', 'API URL saved: ' + normalizedUrl);
  };

  const handleTestConnection = async () => {
    setTesting(true);
    setTestStatus('Testing...');
    const normalizedUrl = normalizeSettingsUrl(apiUrl);

    try {
      const response = await fetchWithTimeout(normalizedUrl + 'items/', {
        method: 'GET',
        timeout: 5000,
      });
      if (response.ok) {
        setTestStatus('✅ Connection successful!');
        Alert.alert('Success', 'Connected to API at: ' + normalizedUrl);
      } else {
        setTestStatus('❌ Server responded with error: ' + response.status);
      }
    } catch (error) {
      setTestStatus('❌ Connection failed: ' + error.message);
      console.error(error);
    }
    setTesting(false);
  };

  const handleLogout = async () => {
    Alert.alert('Logout', 'Are you sure?', [
      { text: 'Cancel' },
      {
        text: 'Logout',
        onPress: async () => {
          await AsyncStorage.removeItem('token');
          navigation.reset({ index: 0, routes: [{ name: 'Login' }] });
        },
      },
    ]);
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Settings</Text>

      <View style={styles.section}>
        <Text style={styles.sectionTitle}>API Configuration</Text>
        <Text style={styles.label}>Current API URL:</Text>
        <Text style={styles.currentUrl}>{apiUrl}</Text>

        <Text style={styles.label}>Update API URL:</Text>
        <TextInput
          style={styles.input}
          placeholder="e.g., http://192.168.1.100:8000/api/"
          value={apiUrl}
          onChangeText={setLocalApiUrl}
          multiline
        />

        <Button title="Save API URL" onPress={handleSaveUrl} color="#0066cc" />

        <View style={styles.spacer} />

        <Button 
          title={testing ? "Testing..." : "Test Connection"} 
          onPress={handleTestConnection}
          disabled={testing}
          color="#28a745"
        />

        {testStatus ? (
          <Text style={styles.testStatus}>{testStatus}</Text>
        ) : null}

        <View style={styles.infoBox}>
          <Text style={styles.infoTitle}>📍 How to find your PC IP:</Text>
          <Text style={styles.infoText}>1. Open Command Prompt on your PC</Text>
          <Text style={styles.infoText}>2. Type: ipconfig</Text>
          <Text style={styles.infoText}>3. Find "IPv4 Address" (usually 192.168.x.x)</Text>
          <Text style={styles.infoText}>4. Use it in the URL above (e.g., http://192.168.1.100:8000/api/)</Text>
        </View>

        <View style={styles.infoBox}>
          <Text style={styles.infoTitle}>🔌 Backend Command:</Text>
          <Text style={styles.infoCode}>python manage.py runserver 0.0.0.0:8000</Text>
        </View>
      </View>

      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Account</Text>
        <Button title="Logout" onPress={handleLogout} color="#dc3545" />
      </View>

      <View style={styles.footer}>
        <Text style={styles.versionText}>Akounto v1.0.0</Text>
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f5f5f5' },
  title: { fontSize: 28, fontWeight: 'bold', padding: 20, paddingBottom: 10, color: '#0066cc' },
  section: { backgroundColor: '#fff', marginHorizontal: 10, marginVertical: 10, padding: 15, borderRadius: 8 },
  sectionTitle: { fontSize: 18, fontWeight: '600', marginBottom: 15, color: '#333' },
  label: { fontSize: 14, fontWeight: '500', marginTop: 15, marginBottom: 5, color: '#666' },
  input: { borderWidth: 1, borderColor: '#ddd', padding: 10, borderRadius: 5, marginBottom: 10, minHeight: 60 },
  currentUrl: { backgroundColor: '#f0f0f0', padding: 10, borderRadius: 5, marginBottom: 15, color: '#333', fontSize: 12 },
  testStatus: { marginTop: 10, padding: 10, borderRadius: 5, textAlign: 'center', fontSize: 14, fontWeight: '500', color: '#28a745' },
  infoBox: { backgroundColor: '#f0f8ff', padding: 12, borderRadius: 5, marginTop: 15, borderLeftWidth: 4, borderLeftColor: '#0066cc' },
  infoTitle: { fontSize: 13, fontWeight: '600', marginBottom: 8, color: '#0066cc' },
  infoText: { fontSize: 12, marginBottom: 4, color: '#555', lineHeight: 18 },
  infoCode: { fontSize: 11, backgroundColor: '#e8f4f8', padding: 8, borderRadius: 3, fontFamily: 'monospace', color: '#0066cc' },
  spacer: { height: 15 },
  footer: { alignItems: 'center', padding: 20, marginTop: 20 },
  versionText: { color: '#999', fontSize: 12 },
});

export default SettingsScreen;
