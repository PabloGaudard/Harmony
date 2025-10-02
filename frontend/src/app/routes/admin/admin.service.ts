import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { environment } from '../../../environments/environment';
import { User } from '../../services/auth.service';
import { BaseModel } from '../../models/base.model';

export interface Company extends BaseModel {
  id: string;
  address: string;
  cnpj: string;
  name: string;
  phone: string;
  active: boolean;
  owner?: User;
}

@Injectable({
  providedIn: 'root',
})
export class AdminService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  getUsers() {
    return this.http.get<User[]>(`${this.endpoint}/user/`);
  }

  getCompanies() {
    return this.http.get<Company[]>(`${this.endpoint}/company/`);
  }

  activateCompany(id: string) {
    return this.http.put(`${this.endpoint}/company/${id}/activate`, {});
  }

  deactivateCompany(id: string) {
    return this.http.put(`${this.endpoint}/company/${id}/deactivate`, {});
  }

  activateUser(id: string) {
    return this.http.put(`${this.endpoint}/user/${id}/activate`, {});
  }
  
  deactivateUser(id: string) {
    return this.http.put(`${this.endpoint}/user/${id}/deactivate`, {});
  }
}
