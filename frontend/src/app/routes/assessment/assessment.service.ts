import { inject, Injectable } from '@angular/core';
import { environment } from '../../../environments/environment';
import { HttpClient } from '@angular/common/http';
import { BaseModel } from '../../models/base.model';
import { Observable } from 'rxjs';

export interface Question extends BaseModel {
  id: number;
  category_id: number;
  text: string;
  symptom: string;
  explanation: string;
  answer?: any;
}

export interface Category extends BaseModel {
  name: string;
  description: string;
  questions: Question[];
}

export type Questionnaire = Category[];

export interface Test extends BaseModel {
  name: string;

  scheduling_id: string;

  available_from: string;

  /** Data/hora até a qual o teste pode ser iniciado e concluído */
  available_until: string;

  /** Data/hora em que o usuário finalizou o teste (pode ser null enquanto estiver em andamento) */
  completed_at?: string;
}

@Injectable({
  providedIn: 'root',
})
export class AssessmentService {
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  getQuestionsByCategory() {
    return this.http.get<Questionnaire>(
      `${this.endpoint}/question/get_by_category`
    );
  }

  submitAnswer(testId: number, questionId: number, answer: any) {
    this.http
      .post(`${this.endpoint}/test/${testId}/answer`, {
        question_id: questionId,
        answer: answer,
      })
      .subscribe();
  }

  getSchedulings() {
    return this.http.get<Test[]>(`${this.endpoint}/test/`);
  }

  setTestCompleted(testId: number) {
    this.http
      .post(`${this.endpoint}/test/${testId}/complete`, {})
      .subscribe();
  }

}
