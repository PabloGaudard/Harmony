import { CanActivateFn, Router, Routes } from '@angular/router';
import { BaseLayoutComponent } from './components/base-layout/base-layout.component';
import { LoginComponent } from './routes/login/login.component';
import { HomeComponent } from './routes/home/home.component';
import { AuthService } from './services/auth.service';
import { inject } from '@angular/core';
import { catchError, map, of } from 'rxjs';
import { AssessmentComponent } from './routes/assessment/assessment.component';
import { DiagnosesComponent } from './routes/diagnoses/diagnoses.component';
import { RegisterComponent } from './routes/register/register.component';
import { AdminComponent } from './routes/admin/admin.component';
import { CompaniesComponent } from './routes/companies/companies.component';
import { CompanyProfileComponent } from './routes/company-profile/company-profile.component';
import { SchedulingComponent } from './routes/scheduling/scheduling.component';
import { ReportComponent } from './routes/report/report.component';

function featureGuard(): CanActivateFn {
  return () => {
    const authService = inject(AuthService);
    const router: Router = inject(Router);

    const role_id = authService.currentUser?.role_id;

    return authService.checkLogin().pipe(
      map(() => true),
      catchError(() => of(router.createUrlTree(['bem-vindo'])))
    );
  };
}

function loginRedirectGuard(): CanActivateFn {
  return () => {
    const authService = inject(AuthService);
    const router: Router = inject(Router);

    return authService.checkLogin().pipe(
      map(() => router.createUrlTree([''])),
      catchError(() => of(true))
    );
  };
}

function adminGuard(): CanActivateFn {
  return () => {
    const authService = inject(AuthService);
    const router: Router = inject(Router);
    const role_id = authService.currentUser?.role_id;

    return authService.checkLogin().pipe(
      map(() => role_id === authService.ROLES.SYSTEM_ADMIN),
      catchError(() => of(router.createUrlTree([''])))
    );
  };
}

function roleRedirectGuard(): CanActivateFn {
  return () => {
    const authService = inject(AuthService);
    const router: Router = inject(Router);

    return authService.checkLogin().pipe(
      map(() => {
        if (authService.currentUser?.role_id === authService.ROLES.SYSTEM_ADMIN) {
          return router.createUrlTree(['admin']);
        }
        else if (authService.currentUser?.role_id === authService.ROLES.COMPANY_ADMIN) {
          return router.createUrlTree(['scheduling']);
        }
        return true;
      }),
      catchError(() => of(router.createUrlTree([''])))
    );
  };
}

export const routes: Routes = [
  {
    path: 'bem-vindo',
    component: HomeComponent,
    data: { showFooter: true },
  },
  {
    path: 'login',
    component: LoginComponent,
    canActivate: [loginRedirectGuard()],
    data: { showFooter: true },
  },
  {
    path: 'register',
    component: RegisterComponent,
    canActivate: [loginRedirectGuard()],
    data: { showFooter: true },
  },
  {
    path: '',
    component: BaseLayoutComponent,
    canActivate: [featureGuard()],
    children: [
      {
        path: '',
        component: DiagnosesComponent,
        canActivate: [roleRedirectGuard()],
      },
      {
        path: 'assessment/:id',
        component: AssessmentComponent,
      },
      {
        path: 'company',
        component: CompanyProfileComponent,
      },
      {
        path: 'scheduling',
        component: SchedulingComponent
      },
      {
        path: 'report/:id',
        component: ReportComponent,
      },
      {
        path: 'admin',
        component: AdminComponent,
        canActivate: [adminGuard()],
        children: [
          {
            path: '',
            component: CompaniesComponent,
          },
        ],
      },
    ],
  },
];
