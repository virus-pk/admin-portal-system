import api from './api';
import { Role, RoleCreate, RoleUpdate, Permission } from '../types';

export const roleService = {
  async getRoles(): Promise<Role[]> {
    const response = await api.get<Role[]>('/api/roles');
    return response.data;
  },

  async getRole(id: number): Promise<Role> {
    const response = await api.get<Role>(`/api/roles/${id}`);
    return response.data;
  },

  async createRole(roleData: RoleCreate): Promise<Role> {
    const response = await api.post<Role>('/api/roles', roleData);
    return response.data;
  },

  async updateRole(id: number, roleData: RoleUpdate): Promise<Role> {
    const response = await api.put<Role>(`/api/roles/${id}`, roleData);
    return response.data;
  },

  async deleteRole(id: number): Promise<void> {
    await api.delete(`/api/roles/${id}`);
  },

  async getPermissions(): Promise<Permission[]> {
    const response = await api.get<Permission[]>('/api/permissions');
    return response.data;
  },
};
