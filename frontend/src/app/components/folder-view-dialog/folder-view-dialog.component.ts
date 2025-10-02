import { Component, inject, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import {
  MAT_DIALOG_DATA,
  MatDialogActions,
  MatDialogClose,
  MatDialogContent,
  MatDialogTitle,
} from '@angular/material/dialog';
import { StorageService } from '../../services/storage.service';
import { MatTableModule } from '@angular/material/table';
import { MatIconModule } from '@angular/material/icon';

interface DialogData {
  company_id: string;
  subfolder: string;
}

@Component({
  selector: 'app-folder-view-dialog',
  imports: [
    MatDialogTitle,
    MatDialogContent,
    MatDialogActions,
    MatButtonModule,
    MatDialogClose,
    MatTableModule,
    MatIconModule
  ],
  templateUrl: './folder-view-dialog.component.html',
  styleUrl: './folder-view-dialog.component.scss',
})
export class FolderViewDialogComponent implements OnInit {
  private storageService = inject(StorageService);
  readonly data = inject<DialogData>(MAT_DIALOG_DATA);

  files: string[] = [];

  ngOnInit() {
    this.storageService
      .listFiles(this.data.company_id, this.data.subfolder)
      .subscribe((response) => {
        this.files = response.files;
      });
  }

  downloadFile(file_name: string) {
    this.storageService.downloadFile(
      this.data.company_id,
      this.data.subfolder,
      file_name
    );
  }
}
