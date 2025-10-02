import { Component, inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import {
  MAT_DIALOG_DATA,
  MatDialogActions,
  MatDialogClose,
  MatDialogContent,
  MatDialogRef,
  MatDialogTitle,
} from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatAutocompleteModule } from '@angular/material/autocomplete';
import { UserService } from '../../services/user.service';
import { AuthService, User } from '../../services/auth.service';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { NgxMaskDirective } from 'ngx-mask';

@Component({
  selector: 'app-colaborador-dialog',
  imports: [
    MatDialogContent,
    MatDialogTitle,
    MatDialogActions,
    MatButtonModule,
    MatDialogClose,
    MatInputModule,
    MatFormFieldModule,
    MatAutocompleteModule,
    ReactiveFormsModule,
    NgxMaskDirective
  ],
  templateUrl: './colaborador-dialog.component.html',
  styleUrl: './colaborador-dialog.component.scss',
})
export class ColaboradorDialogComponent  implements OnInit {
  cargos: any[] = [];
  departamentos: any[] = [];

  userService = inject(UserService);
  authService = inject(AuthService);
  
  readonly data? = inject<User>(MAT_DIALOG_DATA);
  
  dialogRef = inject(MatDialogRef<ColaboradorDialogComponent>);

  private formBuilder = inject(FormBuilder);

  colaboradorForm = this.formBuilder.group({
    name: ['', Validators.required],
    email: ['', [Validators.required, Validators.email]],
    cpf: ['', Validators.required],
    company_role: ['', Validators.required],
    department: ['', Validators.required],
    external_id: [''],
    vinculo: [''],
    tempo_empresa: [''],
    tempo_funcao: [''],
    local_trabalho: [''],
    jornada_trabalho: [''],
    faixa_etaria: [''],
    genero: [''],
    codigo_setor: [''],
    status: [''],
  });

  ngOnInit(): void {
    // Preencher o formulário com os dados do colaborador
    if (this.data) {
      this.colaboradorForm.patchValue(this.data);
    }
  }

  upsertColaborador() {
    const colaborador: Partial<User> = {
      ...this.data
    };

    const userKeys = Object.keys(this.colaboradorForm.controls);
    userKeys.forEach((key) => {
      const value = this.colaboradorForm.get(key)?.value;
      if (value) {
        colaborador[key as keyof User] = value;
      }
    });

    colaborador.company_id = this.authService.currentUser?.company_id;

    this.userService.upsert(colaborador).subscribe((res) => {
      this.dialogRef.close(res);
    });
  }
}
