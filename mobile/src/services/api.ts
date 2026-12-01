/**
 * VeriMedia Forensics - Mobile API Client
 * Connects React Native app to the shared FastAPI backend.
 */

import axios from 'axios';
import { Platform } from 'react-native';

// In Android emulator, 10.0.2.2 points to host machine localhost.
// On physical device on same Wi-Fi, replace with laptop local IP.
const BASE_URL = Platform.OS === 'android' ? 'http://10.0.2.2:8000' : 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: `${BASE_URL}/api/v1`,
  timeout: 30000,
  headers: {
    'Accept': 'application/json',
  }
});

export interface ForensicResult {
  job_uuid: string;
  status: string;
  forensic_verdict: {
    classification: string;
    synthetic_probability: number;
    confidence_score: number;
    risk_tier: string;
  };
  evidence_summary: string[];
  report_pdf_url: string;
}

export const analyzeMedia = async (fileUri: string, filename: string, mimeType: string): Promise<ForensicResult> => {
  const formData = new FormData();
  formData.append('file', {
    uri: fileUri,
    name: filename,
    type: mimeType
  } as any);

  const response = await apiClient.post<ForensicResult>('/analyze', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    }
  });

  return response.data;
};

export const fetchHealth = async () => {
  const response = await axios.get(`${BASE_URL}/api/v1/health`);
  return response.data;
};

