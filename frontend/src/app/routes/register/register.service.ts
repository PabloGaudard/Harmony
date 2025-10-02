import { inject, Injectable } from '@angular/core';
import { environment } from '../../../environments/environment';
import { HttpClient } from '@angular/common/http';
import { ROLES } from '../../services/auth.service';

type SignUpData = {
  company: {
    cnpj: string;
    name: string;
    phone: string;
    address: string;
  };
  user: {
    name: string;
    email: string;
    password: string;
    confirmPassword: string;
    role_id: ROLES
  };
};

@Injectable({
  providedIn: 'root',
})
export class RegisterService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  signUp(data: SignUpData) {
    return this.http.post(`${this.endpoint}/auth/signup`, data);
  }
}
