import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, StyleSheet } from 'react-native';
import { getLedger } from '../services/api';

const LedgerScreen = () => {
  const [ledger, setLedger] = useState([]);

  useEffect(() => {
    const fetchLedger = async () => {
      try {
        const response = await getLedger();
        setLedger(response.data);
      } catch (error) {
        console.error(error);
      }
    };
    fetchLedger();
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Ledger</Text>
      <FlatList
        data={ledger}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.item}>
            <Text>{item.description}</Text>
            <Text>Amount: ${item.amount}</Text>
            <Text>Date: {item.date}</Text>
          </View>
        )}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20 },
  title: { fontSize: 24, marginBottom: 20 },
  item: { padding: 10, borderBottomWidth: 1, borderBottomColor: '#ccc' },
});

export default LedgerScreen;