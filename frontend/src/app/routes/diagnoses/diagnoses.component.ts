import { Component, inject, OnInit } from '@angular/core';
import { AssessmentService, Test } from '../assessment/assessment.service';
import { ChipComponent } from '../../components/chip/chip.component';
import { Router, RouterModule } from '@angular/router';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { formatDate } from '../../utils/formatDate.util';
import { environment } from '../../../environments/environment';
import { MessageDialogService } from '../../components/message-dialog/message-dialog.service';
import { MessageDialogComponent } from '../../components/message-dialog/message-dialog.component';
import { MatDialog } from '@angular/material/dialog';

@Component({
  selector: 'app-diagnoses',
  imports: [ChipComponent, RouterModule, MatProgressSpinnerModule],
  templateUrl: './diagnoses.component.html',
  styleUrl: './diagnoses.component.scss',
})
export class DiagnosesComponent implements OnInit {
  protected tests: Test[] = [];
  private environment = environment;
  private router = inject(Router);
  private dialog = inject(MatDialog);

  private assessmentService = inject(AssessmentService);

  ngOnInit(): void {
    this.assessmentService.getSchedulings().subscribe((tests) => {
      this.tests = tests;
    });
  }

  formatDate = formatDate;

  onDiagnoseClick(test: Test) {
    if (test.completed_at) {
      // if (!this.environment.production) {
      this.router.navigate(['/report', test.scheduling_id]);
      // } else {
      //   this.dialog.open(MessageDialogComponent, {
      //     data: {
      //       title: 'Obrigado por participar!',
      //       message: 'Em breve, o seu diagnóstico estará disponível.',
      //     },
      //   });
      // }
    } else {
      this.router.navigate(['/assessment', test.id]);
    }
  }
}
