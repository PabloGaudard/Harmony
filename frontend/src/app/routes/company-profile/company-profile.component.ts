import {
  AfterViewInit,
  Component,
  inject,
  OnInit,
  ViewChild,
} from '@angular/core';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { AdminService, Company } from '../admin/admin.service';
import { formatDate } from '../../utils/formatDate.util';
import { ChipComponent } from '../../components/chip/chip.component';
import { MatTableDataSource, MatTableModule } from '@angular/material/table';
import { MatMenuModule } from '@angular/material/menu';
import { MatIconModule } from '@angular/material/icon';
import { ROLES, User } from '../../services/auth.service';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog } from '@angular/material/dialog';
import { ColaboradorDialogComponent } from '../../components/colaborador-dialog/colaborador-dialog.component';
import { MatPaginator, MatPaginatorModule } from '@angular/material/paginator';
import { UploadDialogComponent } from '../../components/upload-dialog/upload-dialog.component';

@Component({
  selector: 'app-company-profile',
  imports: [
    MatProgressSpinnerModule,
    ChipComponent,
    MatTableModule,
    MatMenuModule,
    MatIconModule,
    MatButtonModule,
    MatPaginatorModule,
  ],
  templateUrl: './company-profile.component.html',
  styleUrl: './company-profile.component.scss',
})
export class CompanyProfileComponent implements OnInit, AfterViewInit {

  additionalColumns = [
    'external_id',
    'vinculo',
    'tempo_empresa',
    'tempo_funcao',
    'local_trabalho',
    'jornada_trabalho',
    'faixa_etaria',
    'genero',
    'codigo_setor',
    'status',
    'is_manager'
  ];

  displayedColumns: string[] = [
    'name',
    'email',
    'company_role',
    'department',
    'created_at',
    ...this.additionalColumns,
    'active',
    'actions'
  ];

  // array of additional columns actual labels
  additionalColumnsLabels = [
    'ID Externo',
    'Vínculo',
    'Tempo na Empresa',
    'Tempo na Função',
    'Local de Trabalho',
    'Jornada de Trabalho',
    'Faixa Etária',
    'Gênero',
    'Código do Setor',
    'Status',
    'É Gestor'
  ];


  ROLES = ROLES;
  dialog = inject(MatDialog);
  adminService = inject(AdminService);
  users = new MatTableDataSource<User>([]);

  @ViewChild(MatPaginator) paginator!: MatPaginator;

  ngAfterViewInit() {
  }
  
  ngOnInit(): void {
    this.loadUsers();
  }

  loadUsers() {
    this.adminService.getUsers().subscribe((users) => {
      this.users.data = users;
      this.users.paginator = this.paginator;
    });
  }

  activateUser(user: User) {
    this.adminService.activateUser(user.id).subscribe(() => {
      this.users.data = this.users.data.map((u) =>
        u.id === user.id ? { ...u, active: true } : u
      );
    });
  }

  deactivateUser(user: User) {
    this.adminService.deactivateUser(user.id).subscribe(() => {
      this.users.data = this.users.data.map((u) =>
        u.id === user.id ? { ...u, active: false } : u
      );
    });
  }

  formatDate = formatDate;

  openColaboradorDialog(user?: User) {
    const dialogRef = this.dialog.open(ColaboradorDialogComponent, {
      data: user,
      width: '400px',
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result) {
        this.users.data = this.users.data.map((u) =>
          u.id === result.id ? { ...u, ...result } : u
        );
        if (!user) {
          this.users.data.unshift(result);
          this.paginator._changePageSize(this.paginator.pageSize); 

        }
      }
    });
  }

  openUploadDialog() {
    const dialogRef = this.dialog.open(UploadDialogComponent, {
      disableClose: true,
      data: {
        upsert_users: true
      },
    });

    dialogRef.afterClosed().subscribe(() => {
      this.loadUsers();
    });
  }

}
