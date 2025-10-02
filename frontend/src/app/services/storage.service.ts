import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root',
})
export class StorageService {
  private htpp = inject(HttpClient);
  private environment = environment;

  uploadFile(
    file: File,
    upsert_users: boolean,
    company_id?: string,
    subfolder?: string
  ) {
    const formData = new FormData();
    formData.append('file', file, file.name);
    if (company_id) {
      formData.append('company_id', company_id);
    }
    if (upsert_users) {
      formData.append('upsert_users', JSON.stringify(upsert_users));
    }
    if (subfolder) {
      formData.append('subfolder', subfolder);
    }
    return this.htpp.post(
      `${this.environment.apiUrl}/storage/save_file`,
      formData
    );
  }

  listFiles(company_id: string, subfolder: string) {
    return this.htpp.get<FileListResponse>(
      `${this.environment.apiUrl}/storage/list_files?company_id=${company_id}&subfolder=${subfolder}`
    );
  }

  downloadFile(company_id: string, subfolder: string, file_name: string) {
    return this.htpp.get(
      `${this.environment.apiUrl}/storage/download_file?company_id=${company_id}&subfolder=${subfolder}&file_name=${file_name}`,
      { responseType: 'blob' }
    ).subscribe((response) => {
      const blob = new Blob([response], { type: 'application/octet-stream' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = file_name;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
    });
  }
}

type FileListResponse = {
  files: string[];
};
