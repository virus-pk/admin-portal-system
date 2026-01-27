import api from './api';
import { User, UserCreate, UserUpdate } from '../types';

export const userService = {
  async getUsers(): Promise<User[]> {
    const response = await api.get<User[]>('/api/users/');
    return response.data;
  },

  async getUser(id: number): Promise<User> {
    const response = await api.get<User>(`/api/users/${id}`);
    return response.data;
  },

  async createUser(userData: UserCreate): Promise<User> {
    const response = await api.post<User>('/api/users/', userData);
    return response.data;
  },

  async updateUser(id: number, userData: UserUpdate): Promise<User> {
    const response = await api.put<User>(`/api/users/${id}`, userData);
    return response.data;
  },

  async deleteUser(id: number): Promise<void> {
    await api.delete(`/api/users/${id}`);
  },

  async inviteUser(email: string, roleIds: number[]): Promise<void> {
    await api.post('/api/users/invite', { email, role_ids: roleIds });
  },
};
