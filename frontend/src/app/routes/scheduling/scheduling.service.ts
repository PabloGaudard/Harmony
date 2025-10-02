import { inject, Injectable } from '@angular/core';
import { environment } from '../../../environments/environment';
import { HttpClient } from '@angular/common/http';
import { BaseModel } from '../../models/base.model';

export enum SCHEDULING_STATUS {
  PENDENTE = 1,
  FINALIZADO = 2,
}

export interface Scheduling extends BaseModel {
  id: string;
  name: string;
  company_id: string;
  available_from: string;
  available_until: string;
  status: SCHEDULING_STATUS;
  is_individual_test?: boolean;
}
export type Assignee = {
  completed_at: string;
  department: string;
  name: string;
  user_id: string;
};

@Injectable({
  providedIn: 'root',
})
export class SchedulingService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  upsert(scheduling: Partial<Scheduling>) {
    return this.http.post<Scheduling>(
      `${this.endpoint}/scheduling/`,
      scheduling
    );
  }

  getSchedulings(individualTests: boolean) {
    return this.http.get<Scheduling[]>(`${this.endpoint}/scheduling/`, {
      params: {
        individualTests, // Adjust this based on your logic
      },
    });
  }

  getAssignees(schedulingId: string) {
    return this.http.get<Assignee[]>(
      `${this.endpoint}/test/${schedulingId}/assignees`
    );
  }
}
