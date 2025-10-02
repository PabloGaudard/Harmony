import { inject, Injectable } from '@angular/core';
import { environment } from '../../environments/environment';
import { HttpClient } from '@angular/common/http';
import { User } from './auth.service';

type Filters = {
  pageSize?: number;
  search?: string;
  individual_tests?: boolean;
};

@Injectable({
  providedIn: 'root',
})
export class UserService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  upsert(user: Partial<User>) {
    return this.http.post<User>(`${this.endpoint}/user/`, user);
  }

  getAll(filters?: Filters) {
    return this.http.get<User[]>(`${this.endpoint}/user/`, { params: filters });
  }
}
