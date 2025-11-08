// src/utils/api.ts
import axios from "axios";
import type { AxiosRequestConfig } from "axios";

const apiBaseUrl = import.meta.env.VITE_BACKEND_API_URL ;

// Create Axios instance
const api = axios.create({
  baseURL: apiBaseUrl,
  withCredentials: false, // we don’t need cookies for this project
});

// Automatically attach Authorization token (if you decide to add auth later)
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Handle expired token or errors
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config as AxiosRequestConfig & { _retry?: boolean };

    if (error.response?.status === 403 && !originalRequest._retry) {
      originalRequest._retry = true;
      console.warn("Access denied or token expired");

      // Clear all tokens except a safe one if needed
      Object.keys(localStorage).forEach((key) => {
        if (key !== "x_code_verifier") {
          localStorage.removeItem(key);
        }
      });
      sessionStorage.clear();
    }

    return Promise.reject(error);
  }
);

// Helper functions for clean API calls
export const apiGet = async (endpoint: string) => {
  const response = await api.get(endpoint);
  return response.data;
};

export const apiPost = async (endpoint: string, data: any) => {
  const response = await api.post(endpoint, data);
  return response.data;
};

export default api;
