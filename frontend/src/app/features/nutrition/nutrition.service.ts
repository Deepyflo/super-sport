import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { NutritionTip, Recipe } from '../../core/models/api.models';

@Injectable({ providedIn: 'root' })
export class NutritionService {
  private readonly http = inject(HttpClient);

  tipOfDay(): Observable<NutritionTip | null> {
    return this.http.get<NutritionTip | null>('/api/nutrition/tips/today');
  }

  tips(): Observable<NutritionTip[]> {
    return this.http.get<NutritionTip[]>('/api/nutrition/tips');
  }

  recipes(mealType?: string): Observable<Recipe[]> {
    const url = mealType ? `/api/nutrition/recipes?meal_type=${mealType}` : '/api/nutrition/recipes';
    return this.http.get<Recipe[]>(url);
  }
}
