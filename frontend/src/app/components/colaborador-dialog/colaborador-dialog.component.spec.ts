import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ColaboradorDialogComponent } from './colaborador-dialog.component';

describe('ColaboradorDialogComponent', () => {
  let component: ColaboradorDialogComponent;
  let fixture: ComponentFixture<ColaboradorDialogComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ColaboradorDialogComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(ColaboradorDialogComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
