import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeSentiment = async (text, languagePair = 'auto') => {
  try {
    const response = await api.post('/api/analyze', {
      text,
      language_pair: languagePair,
    });
    return response.data;
  } catch (error) {
    console.error('Error analyzing sentiment:', error);
    throw error;
  }
};

export const analyzeBatch = async (texts, languagePair = 'auto') => {
  try {
    const response = await api.post('/api/analyze/batch', {
      texts,
      language_pair: languagePair,
    });
    return response.data;
  } catch (error) {
    console.error('Error analyzing batch:', error);
    throw error;
  }
};

export const getSupportedLanguages = async () => {
  try {
    const response = await api.get('/api/supported-languages');
    return response.data;
  } catch (error) {
    console.error('Error fetching supported languages:', error);
    throw error;
  }
};

export const checkHealth = async () => {
  try {
    const response = await api.get('/api/health');
    return response.data;
  } catch (error) {
    console.error('Error checking health:', error);
    throw error;
  }
};

export default api;
