import { ComponentFixture, TestBed } from '@angular/core/testing';

import { FolderViewDialogComponent } from './folder-view-dialog.component';

describe('FolderViewDialogComponent', () => {
  let component: FolderViewDialogComponent;
  let fixture: ComponentFixture<FolderViewDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [FolderViewDialogComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(FolderViewDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
