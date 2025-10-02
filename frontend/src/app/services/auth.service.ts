import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { environment } from '../../environments/environment';
import { Router } from '@angular/router';
import { CookieService } from 'ngx-cookie-service';
import { map, Observable } from 'rxjs';

export enum ROLES {
  SYSTEM_ADMIN = 1,
  COMPANY_ADMIN = 2,
}

export type User = {
  id: string;
  name: string;
  email: string;
  role_id?: ROLES;
  company_id?: string;
  is_manager: boolean;
};

@Injectable({
  providedIn: 'root',
})
export class AuthService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;
  
  public readonly cookieService = inject(CookieService);
  public readonly router = inject(Router);
  readonly ROLES  = ROLES;

  private _isLoggedIn: boolean = false;

  public get isLoggedIn(): boolean {
    return this._isLoggedIn;
  }

  public currentUser?: User;

  login(email: string, password: string) {
    this.http
      .post<{ token: string }>(`${this.endpoint}/auth/login`, {
        email,
        password,
      })
      .subscribe({
        next: ({ token }) => {
          this.setToken(token);
          this.router.navigate(['']);
        },
      });
  }

  logout() {
    while (this.cookieService.get('access_token')) {
      this.cookieService.deleteAll('/');
    }

    this._isLoggedIn = false;
    this.router.navigate(['/login']);
  }

  setToken(token: string) {
    this.cookieService.set('access_token', token, 30, '/');
  }

  checkLogin(): Observable<any> {
    return this.http.get<any>(`${this.endpoint}/auth/check_login`).pipe(
      map((response) => {
        this._isLoggedIn = true;
        this.currentUser = {
          ...response,
        };
        return response;
      })
    );
  }
}
