import { NgClass } from '@angular/common';
import { Component, model } from '@angular/core';
import { MatRippleModule } from '@angular/material/core';

@Component({
  selector: 'app-likert-scale',
  imports: [MatRippleModule, NgClass],
  templateUrl: './likert-scale.component.html',
  styleUrl: './likert-scale.component.scss',
})
export class LikertScaleComponent {

  value = model<number>();

  protected options = [
    { value: 1, label: 'Discordo totalmente' },
    { value: 2, label: 'Discordo' },
    { value: 3, label: 'Neutro' },
    { value: 4, label: 'Concordo' },
    { value: 5, label: 'Concordo totalmente' },
  ];
}
