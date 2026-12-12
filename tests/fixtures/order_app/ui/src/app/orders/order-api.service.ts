import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface OrderView { id: number; customerName: string; quantity: number; status: string; }

@Injectable({ providedIn: 'root' })
export class OrderApiService {
  constructor(private http: HttpClient) {}

  list(keyword: string): Observable<OrderView[]> {
    return this.http.get<OrderView[]>(`/api/orders?keyword=${keyword}`);
  }

  create(body: unknown): Observable<OrderView> {
    return this.http.post<OrderView>('/api/orders', body);
  }

  approve(id: number): Observable<void> {
    return this.http.post<void>(`/api/orders/${id}/approve`, {});
  }
}
