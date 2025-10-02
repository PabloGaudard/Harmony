import { Component, inject } from '@angular/core';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { formatDate } from '../../utils/formatDate.util';
import { ChipComponent } from '../../components/chip/chip.component';
import { MatTableModule } from '@angular/material/table';
import { MatMenuModule } from '@angular/material/menu';
import { MatIconModule } from '@angular/material/icon';
import { AuthService, ROLES, User } from '../../services/auth.service';
import { MatButtonModule } from '@angular/material/button';
import { MatDialog } from '@angular/material/dialog';
import { SchedulingDialogComponent } from '../../components/scheduling-dialog/scheduling-dialog.component';
import {
  Scheduling,
  SCHEDULING_STATUS,
  SchedulingService,
} from './scheduling.service';
import { AssigneesStatusDialogComponent } from '../../components/assignees-status-dialog/assignees-status-dialog.component';
import { ActivatedRoute, Router } from '@angular/router';
import { environment } from '../../../environments/environment';
import { UploadDialogComponent } from '../../components/upload-dialog/upload-dialog.component';
import { FolderViewDialogComponent } from '../../components/folder-view-dialog/folder-view-dialog.component';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-scheduling-profile',
  imports: [
    MatProgressSpinnerModule,
    ChipComponent,
    MatTableModule,
    MatMenuModule,
    MatIconModule,
    MatButtonModule,
  ],
  templateUrl: './scheduling.component.html',
  styleUrl: './scheduling.component.scss',
})
export class SchedulingComponent {
  displayedColumns: string[] = [
    'name',
    'available_from',
    'available_until',
    'status',
    'files',
    'actions',
  ];

  ROLES = ROLES;
  dialog = inject(MatDialog);
  schedulingService = inject(SchedulingService);
  authService = inject(AuthService);
  schedulings?: Scheduling[];

  readonly SCHEDULING_STATUS = SCHEDULING_STATUS;

  private router = inject(Router);
  private route = inject(ActivatedRoute);
  protected individualTestsEnabled?: boolean;
  private queryParamsSub?: Subscription;

  ngOnInit(): void {
    
    // watch for changes in the route parameters
    this.queryParamsSub = this.route.queryParams.subscribe((params) => {
      this.individualTestsEnabled = params['individualTests'] === 'true';
      
      this.schedulingService.getSchedulings(this.individualTestsEnabled).subscribe((schedulings) => {
        this.schedulings = schedulings;
      });
      
    });
  }

  ngOnDestroy(): void {
    this.queryParamsSub?.unsubscribe();
  }

  formatDate = formatDate;

  getStatus(schedulingId: string) {
    this.schedulingService.getAssignees(schedulingId).subscribe();
  }

  openAssigneesStatusDialog(schedulingId: string, schedulingName: string) {
    const dialogRef = this.dialog.open(AssigneesStatusDialogComponent, {
      data: {
        schedulingId,
        schedulingName,
      },
    });
  }

  openSchedulingDialog(scheduling?: Scheduling) {
    const dialogRef = this.dialog.open(SchedulingDialogComponent, {
      width: '400px',
      data: {
        ...scheduling,
        is_individual_test: this.individualTestsEnabled,
      },
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result) {
        if (this.schedulings) {
          this.schedulings = this.schedulings.map((u) =>
            u.id === result.id ? { ...u, ...result } : u
          );
        }

        if (!scheduling) {
          if (this.schedulings) {
            this.schedulings.unshift(result);
          } else {
            this.schedulings = [result];
          }
        }
      }
    });
  }

  openUploadDialog(scheduling: Scheduling) {
    const dialogRef = this.dialog.open(UploadDialogComponent, {
      disableClose: true,
      data: {
        company_id: scheduling.company_id,
        subfolder: scheduling.id,
      },
    });

    // dialogRef.afterClosed().subscribe(() => {
    //   this.loadUsers();
    // });
  }

  openFolderViewDialog(scheduling: Scheduling) {
    const dialogRef = this.dialog.open(FolderViewDialogComponent, {
      data: {
        company_id: scheduling.company_id,
        subfolder: scheduling.id,
      },
    });
  }

  onSchedulingClick(scheduling: Scheduling) {
    if (scheduling.status === SCHEDULING_STATUS.FINALIZADO) {
      this.router.navigate(['/report', scheduling.id]);
    } else {
      this.openAssigneesStatusDialog(scheduling.id, scheduling.name);
    }
  }
}
