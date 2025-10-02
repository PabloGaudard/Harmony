import { Component, inject, OnInit } from '@angular/core';
import { MatChipsModule } from '@angular/material/chips';
import { MatIconModule } from '@angular/material/icon';
import { MatRadioModule } from '@angular/material/radio';
import { MatSliderModule } from '@angular/material/slider';
import { LikertScaleComponent } from '../../components/likert-scale/likert-scale.component';
import { MatButtonModule } from '@angular/material/button';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import { AssessmentService, Questionnaire } from './assessment.service';
import { NgClass } from '@angular/common';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { ActivatedRoute, Router } from '@angular/router';
import { MessageDialogService } from '../../components/message-dialog/message-dialog.service';
import { MatDialog } from '@angular/material/dialog';
import { MessageDialogComponent } from '../../components/message-dialog/message-dialog.component';

@Component({
  selector: 'app-assessment',
  imports: [
    MatChipsModule,
    MatIconModule,
    MatRadioModule,
    MatSliderModule,
    LikertScaleComponent,
    MatProgressBarModule,
    MatButtonModule,
    NgClass,
    MatProgressSpinnerModule,
  ],
  templateUrl: './assessment.component.html',
  styleUrl: './assessment.component.scss',
})
export class AssessmentComponent implements OnInit {
  protected currentStep: number = 0;

  private assessmentService = inject(AssessmentService);
  protected questionnaire: Questionnaire = [];

  private route = inject(ActivatedRoute);
  private router = inject(Router);
  private dialog = inject(MatDialog);

  public readonly demographicQuestions = DEMOGRAPHIC_QUESTIONS;

  get progress(): number {
    return (this.currentStep / this.questionnaire.length) * 100;
  }

  readonly testId = this.route.snapshot.params['id'];

  ngOnInit(): void {
    this.assessmentService
      .getQuestionsByCategory()
      .subscribe((questionnaire) => {
        this.questionnaire = questionnaire;
      });
  }

  submitAnswer(testId: number, questionId: number, answer: any): void {
    this.assessmentService.submitAnswer(testId, questionId, answer);
  }

  nextStep(): void {
    if (this.currentStep < this.questionnaire.length - 1) {
      this.currentStep++;
      this.scrollToTop();
    } else {

      this.assessmentService.setTestCompleted(this.testId);
      
      this.dialog.open(MessageDialogComponent, {
        data: {
          title: 'Obrigado por participar!',
          message: 'Em breve, o seu diagnóstico estará disponível.'
        },
      });

      this.router.navigate(['/']);
    }
  }

  previousStep(): void {
    if (this.currentStep > 0) {
      this.currentStep--;
      this.scrollToTop();
    }
  }

  currentStepCompleted(): boolean {
    const currentQuestion = this.questionnaire[this.currentStep];
    if (currentQuestion) {
      return currentQuestion.questions.every(
        (question) => question.answer !== undefined
      );
    }
    return false;
  }

  scrollToTop(): void {
    window.scrollTo({
      top: 0,
      behavior: 'smooth',
    });
  }
}

const DEMOGRAPHIC_QUESTIONS = [
  {
    text: 'Gênero',
    options: ['Feminino', 'Masculino', 'Outro'],
  },
  {
    text: 'Faixa Etária',
    options: [
      '18-24 anos',
      '25-34 anos',
      '35-44 anos',
      '45-54 anos',
      '55+ anos',
    ],
  },
  {
    text: 'Tempo de Casa',
    options: ['Menos de 1 ano', '1-3 anos', '3-5 anos', 'Mais de 5 anos'],
  },
  {
    text: 'Qual o cargo ou função que exerce hoje dentro da empresa?',
    options: [
      'Assistente / Analista',
      'Especialista',
      'Coordenador / Supervisor',
      'Gerente / Gerente Sr.',
      'Diretoria',
    ],
  },
  {
    text: 'Qual é o seu tipo de contrato?',
    options: ['CLT', 'PJ', 'Estágio', 'Temporário'],
  },
  {
    text: 'Qual o seu turno de trabalho?',
    options: ['Manhã', 'Tarde', 'Noite', 'Turnos alternados'],
  },
  {
    text: 'Quantas horas por semana você costuma trabalhar em média?',
    options: [
      'Menos de 20 horas',
      '21 a 30 horas',
      '31 a 40 horas',
      '41 a 50 horas',
      'Mais de 50 horas',
    ],
  },
  {
    text: 'Qual modalidade de trabalho você realiza?',
    options: ['Presencial', 'Remoto', 'Híbrido'],
  },
];
