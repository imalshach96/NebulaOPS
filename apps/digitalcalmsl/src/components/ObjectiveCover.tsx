import React, {useState} from 'react';
import {View, Text, TextInput, TouchableOpacity, StyleSheet} from 'react-native';

type Result = {
  intent_hint: string;
  entities: string[];
  sentiment: string;
  summary: string;
};

const initialResult: Result = {
  intent_hint: 'unknown',
  entities: [],
  sentiment: 'neutral',
  summary: '',
};

function heuristicProcess(message: string): Result {
  const lower = message.toLowerCase();
  let intent = 'unknown';
  if (['distract', 'focus', 'notification', 'app usage', 'screen time'].some(w => lower.includes(w))) {
    intent = 'distraction';
  } else if (['stress', 'wellbeing', 'sleep', 'mood', 'calm'].some(w => lower.includes(w))) {
    intent = 'wellness';
  }

  const entities: string[] = [];
  if (lower.includes('sleep')) entities.push('sleep');
  if (lower.includes('notifications') || lower.includes('notification')) entities.push('notifications');
  if (lower.includes('apps')) entities.push('apps');

  const sentiment = lower.includes('happy') || lower.includes('good') ? 'positive' : lower.includes('stressed') || lower.includes('angry') ? 'negative' : 'neutral';

  const summary = message.length > 0 ? (message.length > 120 ? message.slice(0, 117) + '...' : message) : '';

  return {intent_hint: intent, entities, sentiment, summary};
}

export const ObjectiveCover: React.FC = () => {
  const [message, setMessage] = useState("I'm stressed about my sleep and keep getting distracted by notifications from apps.");
  const [result, setResult] = useState<Result>(initialResult);

  const onProcess = async () => {
    // Local heuristic first so UI responds offline. Future: call backend API if available.
    const local = heuristicProcess(message);
    setResult(local);

    // If you have a backend endpoint, you can uncomment and adjust this fetch to call it.
    // try {
    //   const resp = await fetch('http://localhost:8000/process', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({message, user_id: 'web-ui'})});
    //   const data = await resp.json();
    //   setResult({...result, ...data});
    // } catch (e) {
    //   // keep local result
    // }
  };

  return (
    <View style={styles.fixedPanel}>
      <Text style={styles.title}>Objective Cover</Text>
      <TextInput
        value={message}
        onChangeText={setMessage}
        multiline
        numberOfLines={3}
        style={styles.input}
        placeholder="Enter user message to analyze"
      />
      <View style={styles.row}>
        <TouchableOpacity style={styles.button} onPress={onProcess}>
          <Text style={styles.buttonText}>Process</Text>
        </TouchableOpacity>
        <TouchableOpacity style={[styles.button, styles.secondary]} onPress={() => { setMessage(''); setResult(initialResult); }}>
          <Text style={[styles.buttonText, styles.secondaryText]}>Clear</Text>
        </TouchableOpacity>
      </View>

      <View style={styles.card}>
        <Text style={styles.cardLabel}>Intent</Text>
        <Text style={styles.cardValue}>{result.intent_hint}</Text>
      </View>
      <View style={styles.card}>
        <Text style={styles.cardLabel}>Entities</Text>
        <Text style={styles.cardValue}>{result.entities.length ? result.entities.join(', ') : '—'}</Text>
      </View>
      <View style={styles.card}>
        <Text style={styles.cardLabel}>Sentiment</Text>
        <Text style={styles.cardValue}>{result.sentiment}</Text>
      </View>
      <View style={styles.card}>
        <Text style={styles.cardLabel}>Summary</Text>
        <Text style={styles.cardValue}>{result.summary || '—'}</Text>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  fixedPanel: {
    position: 'relative' as const,
    backgroundColor: '#ffffff',
    padding: 12,
    borderRadius: 8,
    margin: 12,
    shadowColor: '#000',
    shadowOffset: {width: 0, height: 1},
    shadowOpacity: 0.12,
    shadowRadius: 4,
    elevation: 3,
  },
  title: {
    fontSize: 18,
    fontWeight: 'bold' as const,
    marginBottom: 8,
  },
  input: {
    borderWidth: 1,
    borderColor: '#e2e8f0',
    padding: 8,
    borderRadius: 6,
    minHeight: 64,
    textAlignVertical: 'top' as const,
    marginBottom: 8,
  },
  row: {
    flexDirection: 'row' as const,
    gap: 8,
    marginBottom: 8,
  },
  button: {
    backgroundColor: '#007bff',
    paddingVertical: 8,
    paddingHorizontal: 16,
    borderRadius: 6,
  },
  secondary: {
    backgroundColor: '#f1f5f9',
    marginLeft: 8,
  },
  buttonText: {
    color: '#fff',
    fontWeight: '600' as const,
  },
  secondaryText: {
    color: '#111827',
  },
  card: {
    marginTop: 8,
    padding: 8,
    backgroundColor: '#f8fafc',
    borderRadius: 6,
  },
  cardLabel: {
    color: '#6b7280',
    fontSize: 12,
  },
  cardValue: {
    fontSize: 14,
    marginTop: 4,
  },
});

export default ObjectiveCover;
