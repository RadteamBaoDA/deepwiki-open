import { Component } from '@angular/core';
import { FormBuilder, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { OrderApiService } from './order-api.service';
import { ToastService } from '../toast.service';

@Component({
  selector: 'app-order-create',
  templateUrl: './order-create.component.html',
})
export class OrderCreateComponent {
  form = this.fb.group({
    customerName: ['', [Validators.required, Validators.maxLength(50)]],
    quantity: [1],
  });

  constructor(private fb: FormBuilder, private orderApi: OrderApiService,
              private toast: ToastService, private router: Router) {}

  submit(): void {
    this.orderApi.create(this.form.value).subscribe({
      next: () => {
        this.toast.success('ORDER.CREATED_OK');
        this.router.navigate(['/orders']);
      },
      error: () => this.toast.error('ORDER.CREATE_FAILED'),
    });
  }
}
