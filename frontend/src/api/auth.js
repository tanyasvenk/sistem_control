import axios from "axios";

const API_URL = "http://127.0.0.1:8000/api";

export const loginAPI = async ({ email, password }) => {
    const response = await axios.post(`${API_URL}/auth/login`, { email, password });
    return response.data;
};

export const registerAPI = async ({ username, email, password }) => {
    const response = await axios.post(`${API_URL}/auth/register`, { username, email, password });
    return response.data;
};

export const verifyTokenAPI = async (token) => {
    const response = await axios.get(`${API_URL}/users/me`, {
        headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
};
