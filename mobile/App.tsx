import React, { useState } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, ActivityIndicator, ScrollView, SafeAreaView, StatusBar, Alert } from 'react-native';
import * as ImagePicker from 'expo-image-picker';
import { analyzeMedia, ForensicResult } from './src/services/api';

export default function App() {
  const [selectedUri, setSelectedUri] = useState<string | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [result, setResult] = useState<ForensicResult | null>(null);

  const pickImage = async () => {
    const permissionResult = await ImagePicker.requestMediaLibraryPermissionsAsync();
    if (!permissionResult.granted) {
      Alert.alert('Permission Denied', 'Camera roll access is required to analyze media.');
      return;
    }

    const pickerResult = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ImagePicker.MediaTypeOptions.All,
      allowsEditing: false,
      quality: 1,
    });

    if (!pickerResult.canceled && pickerResult.assets.length > 0) {
      const asset = pickerResult.assets[0];
      setSelectedUri(asset.uri);
      setResult(null);
    }
  };

  const handleRunAnalysis = async () => {
    if (!selectedUri) return;
    setLoading(true);
    try {
      const filename = selectedUri.split('/').pop() || 'media.jpg';
      const ext = filename.split('.').pop()?.toLowerCase();
      const mime = ext === 'mp4' ? 'video/mp4' : 'image/jpeg';
      const data = await analyzeMedia(selectedUri, filename, mime);
      setResult(data);
    } catch (e: any) {
      Alert.alert('Analysis Failed', e.message || 'Could not connect to forensic backend.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="light-content" />
      <ScrollView contentContainerStyle={styles.content}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>VERIMEDIA FORENSICS</Text>
          <Text style={styles.subtitle}>Mobile Digital Forensics & Authenticity</Text>
        </View>

        {/* Action Card */}
        <View style={styles.card}>
          <Text style={styles.cardTitle}>Media Investigation</Text>
          <Text style={styles.cardDesc}>Select an image or video from device storage</Text>

          <TouchableOpacity style={styles.buttonSecondary} onPress={pickImage}>
            <Text style={styles.buttonTextSecondary}>
              {selectedUri ? 'Change Selected Media' : 'Choose Media from Device'}
            </Text>
          </TouchableOpacity>

          {selectedUri && (
            <TouchableOpacity style={styles.buttonPrimary} onPress={handleRunAnalysis} disabled={loading}>
              {loading ? (
                <ActivityIndicator color="#ffffff" />
              ) : (
                <Text style={styles.buttonTextPrimary}>Run Multi-Stream Scan</Text>
              )}
            </TouchableOpacity>
          )}
        </View>

        {/* Results Card */}
        {result && (
          <View style={[styles.card, result.forensic_verdict.risk_tier === 'High' ? styles.cardAlert : styles.cardSuccess]}>
            <Text style={styles.verdictLabel}>FORENSIC VERDICT</Text>
            <Text style={styles.verdictTitle}>{result.forensic_verdict.classification}</Text>

            <View style={styles.metricRow}>
              <View>
                <Text style={styles.metricLabel}>Synthetic Probability</Text>
                <Text style={styles.metricVal}>{(result.forensic_verdict.synthetic_probability * 100).toFixed(1)}%</Text>
              </View>
              <View>
                <Text style={styles.metricLabel}>Calibrated Confidence</Text>
                <Text style={styles.metricVal}>{(result.forensic_verdict.confidence_score * 100).toFixed(1)}%</Text>
              </View>
            </View>

            <Text style={styles.evidenceTitle}>Multi-Stream Findings:</Text>
            {result.evidence_summary.map((finding, idx) => (
              <Text key={idx} style={styles.evidenceItem}>• {finding}</Text>
            ))}
          </View>
        )}
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#070a12' },
  content: { padding: 20 },
  header: { marginBottom: 24, alignItems: 'center' },
  title: { fontSize: 22, fontWeight: '800', color: '#ffffff', letterSpacing: 1 },
  subtitle: { fontSize: 12, color: '#64748b', marginTop: 4 },
  card: { backgroundColor: '#0f172a', borderRadius: 16, padding: 20, marginBottom: 20, borderWidth: 1, borderColor: '#1e293b' },
  cardAlert: { borderColor: '#ef4444' },
  cardSuccess: { borderColor: '#10b981' },
  cardTitle: { fontSize: 16, fontWeight: '700', color: '#ffffff', marginBottom: 4 },
  cardDesc: { fontSize: 12, color: '#64748b', marginBottom: 16 },
  buttonPrimary: { backgroundColor: '#2563eb', borderRadius: 12, paddingVertical: 14, alignItems: 'center', marginTop: 12 },
  buttonTextPrimary: { color: '#ffffff', fontSize: 14, fontWeight: '600' },
  buttonSecondary: { backgroundColor: '#1e293b', borderRadius: 12, paddingVertical: 14, alignItems: 'center' },
  buttonTextSecondary: { color: '#cbd5e1', fontSize: 14, fontWeight: '500' },
  verdictLabel: { fontSize: 10, fontWeight: '700', color: '#94a3b8', letterSpacing: 1, marginBottom: 4 },
  verdictTitle: { fontSize: 20, fontWeight: '800', color: '#ffffff', marginBottom: 16 },
  metricRow: { flexDirection: 'row', justifyContent: 'space-between', marginBottom: 16, paddingBottom: 16, borderBottomWidth: 1, borderBottomColor: '#1e293b' },
  metricLabel: { fontSize: 11, color: '#64748b' },
  metricVal: { fontSize: 18, fontWeight: '700', color: '#ffffff', marginTop: 2 },
  evidenceTitle: { fontSize: 12, fontWeight: '700', color: '#cbd5e1', marginBottom: 6 },
  evidenceItem: { fontSize: 11, color: '#94a3b8', marginBottom: 4, lineHeight: 16 },
});

