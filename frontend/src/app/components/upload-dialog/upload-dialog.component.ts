import { Component, inject } from '@angular/core';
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
import { MatIconModule } from '@angular/material/icon';
import { MatInputModule } from '@angular/material/input';
import { StorageService } from '../../services/storage.service';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatSnackBar } from '@angular/material/snack-bar';

interface DialogData {
  upsert_users: boolean;
  company_id?: string;
  subfolder?: string;
}

@Component({
  selector: 'app-upload-dialog',
  imports: [
    MatDialogTitle,
    MatDialogContent,
    MatDialogActions,
    MatButtonModule,
    MatDialogClose,
    MatFormFieldModule,
    MatInputModule,
    MatIconModule,
    MatProgressSpinnerModule,
  ],
  templateUrl: './upload-dialog.component.html',
  styleUrl: './upload-dialog.component.scss',
})
export class UploadDialogComponent {
  dialogRef = inject(MatDialogRef<UploadDialogComponent>);
  readonly data = inject<DialogData>(MAT_DIALOG_DATA) || {};

  protected loading = false;
  private snackBar = inject(MatSnackBar);

  private storageService = inject(StorageService);
  protected file?: File;

  onSubmit() {
    this.loading = true;
    this.storageService
      .uploadFile(this.file!, this.data.upsert_users, this.data.company_id, this.data.subfolder)
      .subscribe({
        next: () => {
          this.loading = false;
          this.dialogRef.close();
          if (this.data.upsert_users) {
            this.snackBar.open('Colaboradores cadastrados com sucesso', 'ok');
          } else {
            this.snackBar.open('Arquivo anexado com sucesso', 'ok');
          }
        },
        error: () => {
          this.loading = false;
        },
      });
  }

  onFileSelected(event: Event) {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      const file = input.files[0];
      console.log('Selected file:', file);
      this.file = file;
    }
  }

  get acceptedExtensions() {
    if (this.data.upsert_users) {
      return '.xlsx, .xls';
    }
    return '*';
  }
}
