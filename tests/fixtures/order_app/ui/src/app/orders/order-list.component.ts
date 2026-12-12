import { Component, OnInit } from '@angular/core';
import { OrderApiService, OrderView } from './order-api.service';

@Component({
  selector: 'app-order-list',
  templateUrl: './order-list.component.html',
})
export class OrderListComponent implements OnInit {
  orders: OrderView[] = [];
  keyword = '';

  constructor(private orderApi: OrderApiService) {}

  ngOnInit(): void {
    this.search();
  }

  search(): void {
    this.orderApi.list(this.keyword).subscribe(rows => (this.orders = rows));
  }
}
