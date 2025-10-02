import { Component, effect, inject, OnInit, signal } from '@angular/core';
import { MatIconModule } from '@angular/material/icon';
import { MatTableModule } from '@angular/material/table';
import {
  DotComponent,
  getRiskBgClass,
} from '../../components/dot/dot.component';
import { ReportService } from './report.service';
import { ActivatedRoute } from '@angular/router';
import { Report } from './report.service';
import { MatProgressSpinnerModule } from '@angular/material/progress-spinner';
import { ChipComponent } from '../../components/chip/chip.component';
import { BaseChartDirective } from 'ng2-charts';
import { ChartData, ChartOptions } from 'chart.js';
import { NgTemplateOutlet } from '@angular/common';
import { MediaMatcher } from '@angular/cdk/layout';
import { MatSelectModule } from '@angular/material/select';
import { FormsModule } from '@angular/forms';
import { MatButtonModule } from '@angular/material/button';
import { MatMenuModule } from '@angular/material/menu';
import { MatTooltipModule } from '@angular/material/tooltip';
import { AuthService } from '../../services/auth.service';

export enum RISK {
  Baixo = 'Baixo',
  Medio = 'Médio',
  Alto = 'Alto',
  Critico = 'Crítico',
}

export type RiskMatrix = {
  pilarName: string;
  gravity: RISK;
  probability: RISK;
  riskLevel: RISK;
  riskDistribution: RiskDistribution;
  description: string;
  sideEffect: string;
}[];

type RiskDistribution = {
  grave: number;
  moderado: number;
  normal: number;
};

const mesesDoAno: { [key: number]: string } = {
  1: 'Janeiro',
  2: 'Fevereiro',
  3: 'Março',
  4: 'Abril',
  5: 'Maio',
  6: 'Junho',
  7: 'Julho',
  8: 'Agosto',
  9: 'Setembro',
  10: 'Outubro',
  11: 'Novembro',
  12: 'Dezembro',
};

@Component({
  selector: 'app-report',
  imports: [
    MatIconModule,
    MatTableModule,
    DotComponent,
    MatProgressSpinnerModule,
    ChipComponent,
    BaseChartDirective,
    NgTemplateOutlet,
    MatSelectModule,
    FormsModule,
    MatButtonModule,
    MatMenuModule,
    MatTooltipModule,
  ],
  templateUrl: './report.component.html',
  styleUrl: './report.component.scss',
})
export class ReportComponent implements OnInit {
  displayedColumns: string[] = ['position', 'name', 'weight', 'symbol'];
  legendaColumns: string[] = ['risk', 'cor', 'significado', 'acaoRecomendada'];
  dataSource?: Report;

  private reportService = inject(ReportService);
  private route = inject(ActivatedRoute);
  protected authService = inject(AuthService);

  departmentFilterControl = signal<string | undefined>(undefined);

  protected riskDistribution?: RiskDistribution;
  protected interpretacaoRiscoGeral?: string;

  protected getRiskBgClass = getRiskBgClass;

  protected pilarNames: string[] = [];

  protected RISK = RISK;

  readonly mesesDoAno = mesesDoAno;

  protected readonly isMobile = signal(true);

  private readonly _mobileQuery: MediaQueryList;
  private readonly _mobileQueryListener: () => void;

  constructor() {
    const media = inject(MediaMatcher);

    this._mobileQuery = media.matchMedia('(max-width: 768px)');
    this.isMobile.set(this._mobileQuery.matches);
    this._mobileQueryListener = () =>
      this.isMobile.set(this._mobileQuery.matches);
    this._mobileQuery.addEventListener('change', this._mobileQueryListener);

    effect(() => {
      const filter = this.departmentFilterControl();
      this.dataSource = undefined;
      this.loadReport();
    });
  }

  ngOnDestroy(): void {
    this._mobileQuery.removeEventListener('change', this._mobileQueryListener);
  }

  barChartData: ChartData = {
    labels: ['Normal', 'Moderado', 'Grave'],
    datasets: [
      {
        label: 'Dataset 1',
        data: [0, 0, 0],
        backgroundColor: ['#00c950', '#ff6900', '#fb2c36'],
      },
    ],
  };
  barChartOptions: ChartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
      },
      title: {
        display: false,
      },
    },
  };

  legendaDataSource: {
    risk: RISK;
    cor: string;
    acaoRecomendada: string;
  }[] = [
    {
      risk: RISK.Critico,
      cor: 'Preto',
      acaoRecomendada: 'Intervenção imediata obrigatória',
    },
    {
      risk: RISK.Alto,
      cor: 'Vermelho',
      acaoRecomendada: 'Ações corretivas em 30 dias',
    },
    {
      risk: RISK.Medio,
      cor: 'Laranja',
      acaoRecomendada: 'Monitoramento mensal',
    },
    { risk: RISK.Baixo, cor: 'Verde', acaoRecomendada: 'Manter observação' },
  ];

  insights: string[] = [];

  gerarInsights(dados: RiskMatrix): string[] {
    const insights: string[] = [];

    const frasesRiscoGeral = [
      (percent: number, pilar: string) =>
        `${percent}% de risco identificado no pilar "${pilar}", indicando a necessidade de ajustes e melhorias.`,
      (percent: number, pilar: string) =>
        `No pilar "${pilar}", ${percent}% de risco foi detectado, recomendando-se ações preventivas.`,
      (percent: number, pilar: string) =>
        `${percent}% de risco está presente no pilar "${pilar}", sugerindo intervenções para mitigar impactos.`,
      (percent: number, pilar: string) =>
        `Há indícios de fragilidade no pilar "${pilar}", com ${percent}% de risco identificado.`,
    ];

    const frasesRiscoGrave = [
      (percent: number, pilar: string) =>
        `${percent}% de risco grave identificado no pilar "${pilar}", representando uma área crítica que demanda atenção urgente.`,
      (percent: number, pilar: string) =>
        `O pilar "${pilar}" apresenta ${percent}% de risco grave, sendo um sinal de alerta claro.`,
      (percent: number, pilar: string) =>
        `${percent}% de risco grave foi detectado no pilar "${pilar}", indicando alta vulnerabilidade.`,
      (percent: number, pilar: string) =>
        `${percent}% de risco grave no pilar "${pilar}" evidencia um foco de tensão que deve ser tratado com prioridade.`,
    ];

    for (const item of dados) {
      const { pilarName, riskDistribution } = item;
      const grave = riskDistribution.grave;
      const moderado = riskDistribution.moderado;
      const riscoTotal = grave + moderado;

      if (riscoTotal >= 50) {
        const fraseAleatoria =
          frasesRiscoGeral[Math.floor(Math.random() * frasesRiscoGeral.length)];
        insights.push(fraseAleatoria(riscoTotal, pilarName));
      }
      else if (grave >= 50) {
        const fraseAleatoria =
          frasesRiscoGrave[Math.floor(Math.random() * frasesRiscoGrave.length)];
        insights.push(fraseAleatoria(grave, pilarName));
      }
      else {
        insights.push(
          `O pilar "${pilarName}" apresenta uma situação relativamente estável, com ${riskDistribution.normal}% dos colaboradores em condição normal.`
        );
      }
    }

    return insights;
  }

  calcularMediasGerais(dados: RiskMatrix): RiskDistribution {
    let totalGrave = 0;
    let totalModerado = 0;
    let totalNormal = 0;

    for (const item of dados) {
      totalGrave += item.riskDistribution.grave;
      totalModerado += item.riskDistribution.moderado;
      totalNormal += item.riskDistribution.normal;
    }

    const quantidade = dados.length;

    return {
      grave: parseFloat((totalGrave / quantidade).toFixed(2)),
      moderado: parseFloat((totalModerado / quantidade).toFixed(2)),
      normal: parseFloat((totalNormal / quantidade).toFixed(2)),
    };
  }

  interpretarMediasGerais(medias: {
    grave: number;
    moderado: number;
    normal: number;
  }): string {
    const { grave, moderado, normal } = medias;

    const totalRisco = grave + moderado;
    let riscoGeral: string;

    if (grave >= 50) {
      riscoGeral = `Há um elevado nível de risco grave (média de ${grave}%), o que indica uma situação crítica que exige atenção imediata dos líderes.`;
    } else if (totalRisco >= 50) {
      riscoGeral = `A média combinada de risco grave e moderado atinge ${totalRisco}%, sugerindo vulnerabilidades importantes nos pilares avaliados.`;
    } else {
      riscoGeral = `A média de risco geral é relativamente baixa, com ${normal}% dos colaboradores em situação considerada normal.`;
    }

    return `Em termos gerais, as médias de risco são: ${grave}% grave, ${moderado}% moderado e ${normal}% normal. ${riscoGeral}`;
  }

  getHighestRiskLabel(risk: RiskDistribution): RISK {
    const { grave, moderado, normal } = risk;

    if (grave >= moderado && grave >= normal) {
      return RISK.Alto;
    } else if (moderado >= grave && moderado >= normal) {
      return RISK.Medio;
    } else {
      return RISK.Baixo;
    }
  }

  getHighestRiskNumber(risk: RiskDistribution): number {
    const { grave, moderado, normal } = risk;
    return Math.max(grave, moderado, normal);
  }

  fatoresDeRisco: RiskMatrix = [];

  getFatoresDeRisco(): RiskMatrix {
    return (
      this.dataSource?.riskMatrix.filter(
        (item) =>
          item.riskLevel === RISK.Alto || item.riskLevel === RISK.Critico
      ) || []
    );
  }

  ngOnInit(): void {
    this.loadReport();
  }

  loadReport() {
    const schedulingId = this.route.snapshot.params['id'];

    this.reportService
      .getReport(schedulingId, this.departmentFilterControl())
      .subscribe((data) => {
        this.dataSource = data;
        this.insights = this.gerarInsights(data.riskMatrix);
        // this.insights = this.insights.slice(0, 5);

        this.riskDistribution = this.calcularMediasGerais(data.riskMatrix);
        this.barChartData.datasets[0].data = [
          this.riskDistribution.normal,
          this.riskDistribution.moderado,
          this.riskDistribution.grave,
        ];

        this.interpretacaoRiscoGeral = this.interpretarMediasGerais(
          this.riskDistribution
        );

        this.pilarNames = data.riskMatrix.map((item) => item.pilarName);

        this.fatoresDeRisco = this.getFatoresDeRisco();
      });
  }

  printPage(): void {
    window.print();
  }
}
