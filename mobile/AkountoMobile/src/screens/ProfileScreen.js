import React, { useEffect, useState } from 'react';
import { View, Text, TextInput, Button, Alert, ScrollView, StyleSheet, ActivityIndicator } from 'react-native';
import { getProfile, updateProfile } from '../services/api';

const ProfileScreen = ({ navigation }) => {
  const [profile, setProfile] = useState({
    username: '',
    email: '',
    first_name: '',
    last_name: '',
    business_name: '',
    address: '',
    contact: '',
    nic: '',
    payment_method: '',
  });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  const loadProfile = async () => {
    try {
      const response = await getProfile();
      setProfile(response.data);
    } catch (error) {
      console.error('Profile load failed:', error);
      Alert.alert('Error', 'Unable to load your profile.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadProfile();
  }, []);

  const handleChange = (key, value) => setProfile({ ...profile, [key]: value });

  const handleSave = async () => {
    setSaving(true);
    try {
      await updateProfile(profile);
      Alert.alert('Success', 'Profile updated successfully.');
    } catch (error) {
      console.error('Saving profile failed:', error);
      const message = error.response?.data?.detail || error.message || 'Unable to update profile.';
      Alert.alert('Error', message);
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <View style={[styles.container, styles.centered]}>
        <ActivityIndicator size="large" color="#0066cc" />
      </View>
    );
  }

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      <Text style={styles.title}>My Profile</Text>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Username</Text>
        <TextInput value={profile.username} editable={false} style={[styles.input, styles.disabled]} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Email</Text>
        <TextInput value={profile.email} editable={false} style={[styles.input, styles.disabled]} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>First Name</Text>
        <TextInput value={profile.first_name} onChangeText={(value) => handleChange('first_name', value)} style={styles.input} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Last Name</Text>
        <TextInput value={profile.last_name} onChangeText={(value) => handleChange('last_name', value)} style={styles.input} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Business Name</Text>
        <TextInput value={profile.business_name} onChangeText={(value) => handleChange('business_name', value)} style={styles.input} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Address</Text>
        <TextInput value={profile.address} onChangeText={(value) => handleChange('address', value)} style={styles.input} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Contact</Text>
        <TextInput value={profile.contact} onChangeText={(value) => handleChange('contact', value)} style={styles.input} keyboardType="phone-pad" />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>NIC</Text>
        <TextInput value={profile.nic} onChangeText={(value) => handleChange('nic', value)} style={styles.input} />
      </View>

      <View style={styles.fieldGroup}>
        <Text style={styles.label}>Payment Method</Text>
        <TextInput value={profile.payment_method} onChangeText={(value) => handleChange('payment_method', value)} style={styles.input} />
      </View>

      <Button title={saving ? 'Saving...' : 'Save Profile'} onPress={handleSave} disabled={saving} color="#0066cc" />
      <View style={styles.spacer} />
      <Button title="Back" onPress={() => navigation.goBack()} color="#999" />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f5f5f5' },
  content: { padding: 20 },
  centered: { justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 26, fontWeight: 'bold', marginBottom: 20, color: '#0066cc' },
  fieldGroup: { marginBottom: 15 },
  label: { marginBottom: 6, fontSize: 14, color: '#555' },
  input: { borderWidth: 1, borderColor: '#ddd', borderRadius: 6, backgroundColor: '#fff', padding: 12, fontSize: 16 },
  disabled: { backgroundColor: '#f0f0f0', color: '#999' },
  spacer: { height: 10 },
});

export default ProfileScreen;
