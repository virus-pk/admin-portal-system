import api from './api';
import { LoginCredentials, AuthTokens, User } from '../types';

export const authService = {
  async login(credentials: LoginCredentials): Promise<{ tokens: AuthTokens; user: User }> {
    const tokensResponse = await api.post<AuthTokens>('/api/auth/login', credentials);
    const userResponse = await api.get<User>('/api/auth/me', {
      headers: {
        Authorization: `Bearer ${tokensResponse.data.access_token}`,
      },
    });

    return {
      tokens: tokensResponse.data,
      user: userResponse.data,
    };
  },

  async getCurrentUser(): Promise<User> {
    const response = await api.get<User>('/api/auth/me');
    return response.data;
  },

  async logout(): Promise<void> {
    await api.post('/api/auth/logout');
  },
};
