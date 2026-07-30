import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, StyleSheet, ActivityIndicator, RefreshControl } from 'react-native';
import { getLedger, normalizeListResponse } from '../services/api';

const LedgerScreen = () => {
  const [ledger, setLedger] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const fetchLedger = async () => {
    try {
      const response = await getLedger();
      setLedger(normalizeListResponse(response.data));
    } catch (error) {
      console.error('Error fetching ledger:', error);
      setLedger([]);
    } finally {
      setLoading(false);
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await fetchLedger();
    setRefreshing(false);
  };

  useEffect(() => {
    fetchLedger();
  }, []);

  if (loading) {
    return (
      <View style={[styles.container, styles.centerContent]}>
        <ActivityIndicator size="large" color="#0000ff" />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Payment History</Text>
      {ledger.length === 0 ? (
        <View style={styles.emptyContainer}>
          <Text style={styles.emptyText}>No transactions yet</Text>
        </View>
      ) : (
        <FlatList
          data={ledger}
          keyExtractor={(item) => item.id.toString()}
          renderItem={({ item }) => (
            <View style={styles.item}>
              <Text style={styles.description}>{item.description || `${item.method?.toUpperCase() || ''} ${item.entry || ''}`}</Text>
              {item.who_paid_name && item.client_vendor_name ? (
                <Text style={styles.meta}>
                  {item.who_paid_name} → {item.client_vendor_name}
                </Text>
              ) : null}
              <View style={styles.itemHeader}>
                <Text style={[styles.amount, item.amount > 0 ? styles.credit : styles.debit]}>
                  {item.amount > 0 ? '+' : ''}${item.amount}
                </Text>
                <Text style={styles.tag}>{item.method?.charAt(0).toUpperCase() + item.method?.slice(1)}</Text>
              </View>
              <Text style={styles.date}>
                {item.date ? new Date(item.date).toLocaleDateString() : 'N/A'}
              </Text>
            </View>
          )}
          refreshControl={
            <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
          }
        />
      )}
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, backgroundColor: '#f5f5f5' },
  centerContent: { justifyContent: 'center', alignItems: 'center' },
  title: { fontSize: 24, marginBottom: 20, fontWeight: 'bold' },
  item: { padding: 12, marginBottom: 8, backgroundColor: 'white', borderRadius: 8, shadowColor: '#000', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.2, shadowRadius: 1.41, elevation: 2 },
  itemHeader: { flexDirection: 'row', justifyContent: 'space-between', marginBottom: 5 },
  description: { fontSize: 14, fontWeight: '500', flex: 1 },
  amount: { fontSize: 14, fontWeight: 'bold' },
  meta: { fontSize: 12, color: '#666', marginBottom: 6 },
  tag: { fontSize: 12, color: '#007bff', fontWeight: '600' },
  credit: { color: '#28a745' },
  debit: { color: '#dc3545' },
  date: { fontSize: 12, color: '#999' },
  emptyContainer: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  emptyText: { fontSize: 16, color: '#999' },
});

export default LedgerScreen;