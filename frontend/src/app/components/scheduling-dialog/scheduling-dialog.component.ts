import { Component, ElementRef, inject, ViewChild } from '@angular/core';
import {
  FormBuilder,
  FormsModule,
  ReactiveFormsModule,
  Validators,
} from '@angular/forms';
import {
  MatAutocompleteModule,
  MatAutocompleteSelectedEvent,
} from '@angular/material/autocomplete';
import { MatButtonModule } from '@angular/material/button';
import {
  MAT_DIALOG_DATA,
  MatDialog,
  MatDialogActions,
  MatDialogClose,
  MatDialogContent,
  MatDialogRef,
  MatDialogTitle,
} from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { AuthService, User } from '../../services/auth.service';
import { MatDatepickerModule } from '@angular/material/datepicker';
import {
  Scheduling,
  SchedulingService,
} from '../../routes/scheduling/scheduling.service';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { MatIconModule } from '@angular/material/icon';
import { MatOptionModule } from '@angular/material/core';
import { Subscription } from 'rxjs';
import { UserService } from '../../services/user.service';
import { ColaboradorDialogComponent } from '../colaborador-dialog/colaborador-dialog.component';

type Option = { id: string; name: string };

@Component({
  selector: 'app-scheduling-dialog',
  imports: [
    MatDialogContent,
    MatDialogTitle,
    MatDialogActions,
    MatButtonModule,
    MatDialogClose,
    MatInputModule,
    MatFormFieldModule,
    MatAutocompleteModule,
    ReactiveFormsModule,
    MatDatepickerModule,
    MatProgressSpinnerModule,
    MatIconModule,
    MatAutocompleteModule,
    MatOptionModule,
    FormsModule,
  ],
  templateUrl: './scheduling-dialog.component.html',
  styleUrl: './scheduling-dialog.component.scss',
})
export class SchedulingDialogComponent {
  cargos: any[] = [];
  departamentos: any[] = [];
  protected loading = false;
  dialog = inject(MatDialog);

  searchSubscription?: Subscription;
  @ViewChild('studentNameInput') studentNameInput!: ElementRef;

  options: Option[] = [];

  onSearch(): void {
    if (this.searchSubscription) this.searchSubscription.unsubscribe();

    const studentName = this.studentNameInput.nativeElement.value;

    if (studentName)
      this.searchSubscription = this.userService
        .getAll({
          // pageSize: 5,
          search: studentName,
          individual_tests: true,
        })
        .subscribe((response) => {
          this.options = response;
        });
  }

  displayFn(user: any): string {
    return user && user.name ? user.name : '';
  }

  onStudentSelected(event: MatAutocompleteSelectedEvent): void {
    // if (this.student) {
    //   this.exam.fullName = this.student.name;
    //   this.exam.email = this.student.email;
    //   this.exam.studentId = this.student.id;
    // }
  }

  schedulingService = inject(SchedulingService);
  userService = inject(UserService);
  authService = inject(AuthService);

  readonly data? = inject<Scheduling>(MAT_DIALOG_DATA);

  dialogRef = inject(MatDialogRef<SchedulingDialogComponent>);

  private formBuilder = inject(FormBuilder);

  schedulingForm = this.formBuilder.group({
    participant: [],
    available_from: ['', Validators.required],
    available_until: ['', Validators.required],
  });

  ngOnInit(): void {
    if (this.data) {
      this.schedulingForm
        .get('available_from')
        ?.setValue(this.toISOString(this.data.available_from));
      this.schedulingForm
        .get('available_until')
        ?.setValue(this.toISOString(this.data.available_until));
    }
  }

  private toISOString(date: string): string {
    return new Date(date).toISOString();
  }

  upsertScheduling() {
    this.loading = true;
    const scheduling: Partial<Scheduling> = {
      ...this.data,
    };

    const userKeys = Object.keys(this.schedulingForm.controls);
    userKeys.forEach((key) => {
      const value = this.schedulingForm.get(key)?.value;
      if (value) {
        scheduling[key as keyof Scheduling] = value;
      }
    });

    scheduling.company_id = this.authService.currentUser?.company_id;

    this.schedulingService.upsert(scheduling).subscribe((res) => {
      this.dialogRef.close(res);
      this.loading = false;
    });
  }

  openColaboradorDialog(user?: User) {
    const dialogRef = this.dialog.open(ColaboradorDialogComponent, {
      data: user,
      width: '400px',
    });

    dialogRef.afterClosed().subscribe((result) => {
      if (result) {
        this.options = [result];

        // set schedulingForm participant value to be the first option
        this.schedulingForm.get('participant')?.setValue(result);

        // this.users.data = this.users.data.map((u) =>
        //   u.id === result.id ? { ...u, ...result } : u
        // );
        // if (!user) {
        //   this.users.data.unshift(result);
        //   this.paginator._changePageSize(this.paginator.pageSize);
        // }
      }
    });
  }
}
