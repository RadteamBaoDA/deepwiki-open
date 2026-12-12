import { Routes } from '@angular/router';
import { OrderListComponent } from './orders/order-list.component';
import { OrderCreateComponent } from './orders/order-create.component';
import { OrderDetailComponent } from './orders/order-detail.component';

export const routes: Routes = [
  { path: '', redirectTo: 'orders', pathMatch: 'full' },
  { path: 'orders', component: OrderListComponent },
  { path: 'orders/new', component: OrderCreateComponent },
  { path: 'orders/:id', component: OrderDetailComponent },
];
