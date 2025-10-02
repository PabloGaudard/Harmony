import { Component, input } from '@angular/core';
import { RISK } from '../../routes/report/report.component';

export function getRiskBgClass(risk: RISK): string {
  switch (risk) {
    case RISK.Baixo:
      return 'bg-green-500';
    case RISK.Medio:
      return 'bg-orange-500';
    case RISK.Alto:
      return 'bg-red-500';
    case RISK.Critico:
      return 'bg-black';
    default:
      return '';
  }
}

@Component({
  selector: 'app-dot',
  imports: [],
  templateUrl: './dot.component.html',
  styleUrl: './dot.component.scss',
})
export class DotComponent {
  risk = input.required<RISK>();
  showLabel = input<boolean>(true);

  private RISK = RISK;

  get bgClass(): string {
    return getRiskBgClass(this.risk());
  }

  get textClass(): string {
    switch (this.risk()) {
      case RISK.Baixo:
        return 'text-green-500';
      case RISK.Medio:
        return 'text-orange-500';
      case RISK.Alto:
        return 'text-red-500';
      case RISK.Critico:
        return 'text-black';
      default:
        return '';
    }
  }
}
