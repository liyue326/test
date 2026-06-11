import axios from 'axios';

const apiBaseUrl = import.meta.env.VITE_API_BASE || 'http://localhost:8000';

export const login = (credentials) => {
  return axios.post(`${apiBaseUrl}/api/auth/token`, credentials);
};

export const register = (userInfo) => {
  return axios.post(`${apiBaseUrl}/api/auth/register`, userInfo);
};