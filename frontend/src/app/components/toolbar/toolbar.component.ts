import { Component, inject, OnDestroy, OnInit } from '@angular/core';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { AuthService } from '../../services/auth.service';
import { Router, RouterModule } from '@angular/router';
import { Subscription } from 'rxjs';
import { MatMenuModule } from '@angular/material/menu';
import { NgTemplateOutlet } from '@angular/common';

@Component({
  selector: 'app-toolbar',
  imports: [
    MatIconModule,
    MatButtonModule,
    RouterModule,
    MatMenuModule,
    NgTemplateOutlet,
  ],
  templateUrl: './toolbar.component.html',
  styleUrl: './toolbar.component.scss',
})
export class ToolbarComponent implements OnInit, OnDestroy {
  protected authService = inject(AuthService);
  protected router = inject(Router);

  protected currentPath: string = '';
  private subscription?: Subscription;

  ngOnInit(): void {
    this.subscription = this.router.events.subscribe(() => {
      this.currentPath = this.router.url;
    });
  }

  ngOnDestroy = () => {
    if (this.subscription) {
      this.subscription.unsubscribe();
    }
  };
}
