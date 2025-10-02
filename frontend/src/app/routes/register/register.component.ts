import { Component, inject, OnInit } from '@angular/core';
import {
  FormBuilder,
  FormGroup,
  FormsModule,
  ReactiveFormsModule,
  Validators,
} from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatDividerModule } from '@angular/material/divider';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { Router, RouterModule } from '@angular/router';
import { NgxMaskDirective } from 'ngx-mask';
import { RegisterService } from './register.service';
import { MatDialog } from '@angular/material/dialog';
import { MessageDialogComponent } from '../../components/message-dialog/message-dialog.component';
import { ROLES } from '../../services/auth.service';

@Component({
  selector: 'app-register',
  imports: [
    MatInputModule,
    MatFormFieldModule,
    FormsModule,
    MatButtonModule,
    MatIconModule,
    ReactiveFormsModule,
    MatDividerModule,
    RouterModule,
    NgxMaskDirective,
  ],
  templateUrl: './register.component.html',
  styleUrl: './register.component.scss',
})
export class RegisterComponent {
  private formBuilder = inject(FormBuilder);
  private registerService = inject(RegisterService);
  readonly dialog = inject(MatDialog);
  private router = inject(Router);

  private ROLES = ROLES;

  signUpForm: FormGroup = this.formBuilder.group({
    name: ['', Validators.required],
    lastName: ['', Validators.required],
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(6)]],
    confirmPassword: ['', [Validators.required, Validators.minLength(6)]],
  });

  companyForm: FormGroup = this.formBuilder.group({
    cnpj: ['', [Validators.required]],
    name: ['', Validators.required],
    phone: ['', Validators.required],
    address: ['', Validators.required],
    employeesCount: ['', Validators.required],
  });

  validateForms() {
    let isValid = true;

    if (this.signUpForm.invalid) {
      isValid = false;
    }
    if (this.companyForm.invalid) {
      isValid = false;
    }

    const { password, confirmPassword } = this.signUpForm.value;

    if (confirmPassword && password !== confirmPassword) {
      isValid = false;
    }

    return isValid;
  }

  signUp() {
    this.registerService
      .signUp({
        company: this.companyForm.value,
        user: {
          ...this.signUpForm.value,
          role_id: this.ROLES.COMPANY_ADMIN
        },
      })
      .subscribe(
        {
          next: () => {
            const dialogRef = this.dialog.open(MessageDialogComponent, {
              data: {
                title: 'Cadastro concluído',
                message: 'O seu cadastro foi realizado com sucesso! Entraremos em contato com você em breve para confirmar a ativação do seu cadastro.', 
              },
            });

            this.router.navigate(['/']);

          },
        }
      );
  }
}
