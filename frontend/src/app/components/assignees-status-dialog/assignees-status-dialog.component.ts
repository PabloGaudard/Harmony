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
import {
  Assignee,
  SchedulingService,
} from '../../routes/scheduling/scheduling.service';
import { MatTableModule } from '@angular/material/table';
import { ChipComponent } from '../chip/chip.component';
import { formatDate } from '../../utils/formatDate.util';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { AuthService } from '../../services/auth.service';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';
import { Test } from '../../routes/assessment/assessment.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-assignees-status-dialog',
  imports: [
    MatDialogContent,
    MatDialogTitle,
    MatDialogActions,
    MatButtonModule,
    MatDialogClose,
    MatTableModule,
    ChipComponent,
    MatProgressSpinnerModule,
  ],
  templateUrl: './assignees-status-dialog.component.html',
  styleUrl: './assignees-status-dialog.component.scss',
})
export class AssigneesStatusDialogComponent implements OnInit {
  schedulingService = inject(SchedulingService);

  dialogRef = inject(MatDialogRef<AssigneesStatusDialogComponent>);

  readonly data = inject<{ schedulingId: string; schedulingName: string }>(
    MAT_DIALOG_DATA
  );
  assignees: Assignee[] = [];

  private authService = inject(AuthService);
  private http = inject(HttpClient);
  public readonly endpoint = environment.apiUrl;

  private router = inject(Router);

  displayedColumns = ['name', 'department', 'status'];

  formatDate = formatDate;

  ngOnInit(): void {
    this.schedulingService
      .getAssignees(this.data.schedulingId)
      .subscribe((assignees) => {
        this.assignees = assignees;
      });
  }

  hasCurrentUserCompletedTheExam(): boolean {
    const result = this.assignees.find((a) => {
      return a.user_id == this.authService.currentUser?.id && a.completed_at;
    });

    return !!result;
  }

  haveAllUsersCompletedTheExam(): boolean {
    return this.assignees.every((a) => a.completed_at);
  }

  getUserTest() {
    this.http
      .get<Test>(`${this.endpoint}/test/scheduling/${this.data.schedulingId}`)
      .subscribe((test) => {
        this.router.navigate(['assessment', test.id]);
        this.dialogRef.close();
      });
  }

  openReport() {
    this.http.post(`${this.endpoint}/scheduling/processing`, {
      scheduling_id: this.data.schedulingId,
    }).subscribe()
    this.router.navigate(['report', this.data.schedulingId]);
    this.dialogRef.close();
  }
}
