import React from 'react';
import { StyleSheet, View, Text, ScrollView } from 'react-native';

export default function PlanCard({ plan }) {
  if (!plan) return null;
  
  // Expecting plan to have { workout: [], diet: [] }
  const { workout, diet } = plan;

  return (
    <ScrollView style={styles.card}>
      <Text style={styles.title}>Today's Plan</Text>
      
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>🏋️‍♀️ Workout</Text>
        {workout && workout.map((item, index) => (
          <View key={index} style={styles.row}>
            <Text style={styles.itemText}>{item.name}</Text>
            <Text style={styles.detailText}>{item.sets}x{item.reps}</Text>
          </View>
        ))}
      </View>

      <View style={styles.section}>
        <Text style={styles.sectionTitle}>🥗 Nutrition</Text>
        {diet && diet.map((item, index) => (
          <View key={index} style={styles.row}>
            <Text style={styles.itemText}>{item.name}</Text>
            <Text style={styles.detailText}>{item.calories} kcal</Text>
          </View>
        ))}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: '#fff',
    borderRadius: 15,
    padding: 20,
    margin: 10,
    elevation: 3,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    maxHeight: 300,
  },
  title: {
    fontSize: 22,
    fontWeight: 'bold',
    marginBottom: 15,
    textAlign: 'center',
    color: '#333',
  },
  section: {
    marginBottom: 20,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    marginBottom: 10,
    color: '#555',
  },
  row: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 8,
    paddingBottom: 8,
    borderBottomWidth: 1,
    borderBottomColor: '#f0f0f0',
  },
  itemText: {
    fontSize: 16,
    color: '#333',
  },
  detailText: {
    fontSize: 16,
    color: '#888',
  },
});

