import { ComponentFixture, TestBed } from '@angular/core/testing';

import { AssigneesStatusDialogComponent } from './assignees-status-dialog.component';

describe('AssigneesStatusDialogComponent', () => {
  let component: AssigneesStatusDialogComponent;
  let fixture: ComponentFixture<AssigneesStatusDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [AssigneesStatusDialogComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(AssigneesStatusDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
