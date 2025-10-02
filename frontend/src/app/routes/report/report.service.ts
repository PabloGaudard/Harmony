import { HttpClient, HttpParams } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { environment } from '../../../environments/environment';
import { RiskMatrix } from './report.component';
import { Observable } from 'rxjs';

export type Report = {
  riskMatrix: RiskMatrix;
  participantCount: number;
  averageSatisfaction: number;
  riskIndex: number;
  riskByDepartment?: {
    department: string;
    riskMatrix: RiskMatrix;
  }[];
  currentMonth: number;
  currentYear: number;
  department?: string;
};

@Injectable({
  providedIn: 'root',
})
export class ReportService {
  private http = inject(HttpClient);
  public readonly environment = environment;

  getReport(schedulingId: string, department?: string): Observable<Report> {
    const params = department
      ? new HttpParams().set('department', department)
      : undefined;

    return this.http.get<Report>(
      `${this.environment.apiUrl}/report/${schedulingId}`,
      { params }
    );
  }
}
