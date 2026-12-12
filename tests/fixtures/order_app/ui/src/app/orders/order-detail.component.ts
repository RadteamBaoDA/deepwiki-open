import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { OrderApiService, OrderView } from './order-api.service';
import { AuthService } from '../auth.service';
import { ToastService } from '../toast.service';

@Component({
  selector: 'app-order-detail',
  templateUrl: './order-detail.component.html',
})
export class OrderDetailComponent {
  order: OrderView = history.state.order;

  constructor(private router: Router, private orderApi: OrderApiService,
              public auth: AuthService, private toast: ToastService) {}

  approve(): void {
    this.orderApi.approve(this.order.id).subscribe({
      next: () => {
        this.toast.success('ORDER.APPROVED_OK');
        this.router.navigate(['/orders']);
      },
      error: () => this.toast.error('ORDER.APPROVE_FAILED'),
    });
  }
}
