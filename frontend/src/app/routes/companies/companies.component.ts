import { Component, inject } from '@angular/core';
import { AdminService, Company } from '../admin/admin.service';
import { User } from '../../services/auth.service';
import { formatDate } from '../../utils/formatDate.util';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { ChipComponent } from '../../components/chip/chip.component';
import { RouterModule } from '@angular/router';
import { MatTableModule } from '@angular/material/table';
import { MatIconModule } from '@angular/material/icon';
import { MatMenuModule } from '@angular/material/menu';
import { MatButtonModule } from '@angular/material/button';
import { NgxMaskDirective } from 'ngx-mask';
import { FormsModule, NgModel } from '@angular/forms';

@Component({
  selector: 'app-companies',
  imports: [
    MatProgressSpinnerModule,
    ChipComponent,
    RouterModule,
    MatTableModule,
    MatIconModule,
    MatMenuModule,
    MatButtonModule,
    NgxMaskDirective,
    FormsModule
  ],
  templateUrl: './companies.component.html',
  styleUrl: './companies.component.scss',
})
export class CompaniesComponent {
  displayedColumns: string[] = [
    'name',
    'phone',
    'email',
    'owner',
    'employeesCount',
    'cnpj',
    'created_at',
    'active',
    'actions',
  ];

  adminService = inject(AdminService);

  companies: Company[] = [];

  ngOnInit(): void {
    this.adminService.getCompanies().subscribe((companies) => {
      this.companies = companies;
    });
  }
  
  activateCompany(company: Company) {
    this.adminService.activateCompany(company.id).subscribe(() => {
      this.companies = this.companies.map((c) =>
        c.id === company.id ? { ...c, active: true } : c
      );
    });
  }
  
  deactivateCompany(company: Company) {
    this.adminService.deactivateCompany(company.id).subscribe(() => {
      this.companies = this.companies.map((c) => 
        c.id === company.id ? { ...c, active: false } : c
      );
    });
  }

  formatDate = formatDate;
}
