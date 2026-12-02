# Maniobra FIJA a la derecha (idea de la usuaria) — búsqueda en la GPU

3000 combinaciones x 600 vueltas (llegada como en la pista: perdido, corrido 3-7 cm a la izquierda, -15..40°); las 15 mejores en 20.000 vueltas nuevas (pista), 10.000 en el duro, 10.000 centradas y 10.000 torcidas ±5 cm. 330 s.

| Maniobra | Pista: completa / izq / **der** | Pista duro: completa / izq / der | Centrado: completa / izq / der | Torcido ±5 cm: izq / der | Pasos atrás en la V |
| --- | --- | --- | --- | --- | --- |
| K (v19) | 83.1% / 87.9% / **53.0%** | 72.1% / 81.0% / 46.9% | 90.9% / 96.4% / 94.1% | 94.3% / 85.9% | 26.5 |
| K2 (v21, activa) | 83.2% / 87.9% / **39.6%** | 72.3% / 81.0% / 34.8% | 91.4% / 96.4% / 92.7% | 94.3% / 80.1% | 25.2 |
| fija #3 | 84.3% / 86.7% / **73.7%** | 73.0% / 80.6% / 59.4% | 83.2% / 96.3% / 90.7% | 93.4% / 89.7% | 30.3 |
| fija #9 | 80.5% / 86.2% / **76.7%** | 70.4% / 78.9% / 61.9% | 75.2% / 95.6% / 89.7% | 92.7% / 88.4% | 25.0 |
| fija #6 | 84.8% / 86.8% / **39.6%** | 73.6% / 80.7% / 31.4% | 89.9% / 96.3% / 87.8% | 93.6% / 74.8% | 31.0 |
| fija #2 | 81.5% / 87.4% / **56.4%** | 70.1% / 79.2% / 45.2% | 80.3% / 96.1% / 92.1% | 93.3% / 84.6% | 25.1 |
| fija #8 | 84.3% / 87.6% / **34.5%** | 72.4% / 80.5% / 27.8% | 89.3% / 96.3% / 87.2% | 93.9% / 72.2% | 27.3 |
| fija #1 | 80.6% / 84.1% / **49.3%** | 69.1% / 75.9% / 37.9% | 88.6% / 96.1% / 89.9% | 92.7% / 82.0% | 21.2 |
| fija #5 | 81.9% / 87.3% / **43.4%** | 70.1% / 80.7% / 34.6% | 83.5% / 96.2% / 89.8% | 93.7% / 78.3% | 25.9 |
| fija #14 | 82.9% / 85.2% / **37.0%** | 73.4% / 79.5% / 29.3% | 91.0% / 95.9% / 85.2% | 92.7% / 73.7% | 22.2 |
| fija #7 | 80.9% / 86.2% / **38.9%** | 68.7% / 79.8% / 31.2% | 86.0% / 95.9% / 88.4% | 92.7% / 75.4% | 26.0 |
| fija #13 | 80.9% / 77.0% / **60.6%** | 70.1% / 70.2% / 46.2% | 87.3% / 95.3% / 90.2% | 88.8% / 84.8% | 29.0 |
| fija #4 | 78.5% / 86.8% / **52.0%** | 68.3% / 78.7% / 41.9% | 79.2% / 95.6% / 91.2% | 92.9% / 82.7% | 23.3 |
| fija #11 | 80.9% / 81.0% / **47.9%** | 68.5% / 74.4% / 38.1% | 85.0% / 95.4% / 90.8% | 89.7% / 80.8% | 20.1 |
| fija #10 | 79.7% / 78.9% / **56.4%** | 69.9% / 72.1% / 41.8% | 88.2% / 94.9% / 85.2% | 90.5% / 79.2% | 23.8 |
| fija #12 | 81.6% / 75.8% / **56.8%** | 70.8% / 70.1% / 44.8% | 86.7% / 93.9% / 87.7% | 86.4% / 82.5% | 21.8 |
| fija #15 | 77.3% / 75.3% / **62.0%** | 67.7% / 69.8% / 49.4% | 81.2% / 95.1% / 91.2% | 89.1% / 85.2% | 17.1 |

Valores (solo lo que cambia respecto de la K):

- fija #3: `{"ventana": 54, "busca": 2, "post_bloqueo": 1, "fija_der": 1, "fija_rev": 23, "fija_av_min": 1, "fija_av_max": 52, "fija_tras": 13}`
- fija #9: `{"ventana": 27, "busca": 4, "busca_atras": 14, "post_bloqueo": 3, "fija_der": 1, "fija_rev": 27, "fija_av_max": 16, "fija_tras": 15}`
- fija #6: `{"ventana": 70, "busca": 2, "post_bloqueo": 3, "fija_der": 1, "fija_rev": 17, "fija_av_min": 0, "fija_av_max": 26, "fija_tras": 22}`
- fija #2: `{"ventana": 35, "busca": 4, "busca_atras": 16, "post_bloqueo": 2, "post_forzar": 1, "fija_der": 1, "fija_rev": 22, "fija_av_min": 5, "fija_av_max": 28, "fija_tras": 23}`
- fija #8: `{"ventana": 57, "busca": 3, "busca_atras": 17, "post_bloqueo": 1, "fija_der": 1, "fija_rev": 17, "fija_av_min": 5, "fija_av_max": 17, "fija_tras": 21}`
- fija #1: `{"ventana": 48, "busca_atras": 10, "post_bloqueo": 5, "fija_der": 1, "fija_rev": 18, "fija_av_min": 0, "fija_av_max": 55, "fija_tras": 12}`
- fija #5: `{"ventana": 45, "busca": 3, "post_bloqueo": 1, "fija_der": 1, "fija_rev": 19, "fija_av_min": 12, "fija_av_max": 59, "fija_tras": 22}`
- fija #14: `{"ventana": 35, "busca": 2, "busca_atras": 15, "post_bloqueo": 9, "fija_der": 1, "fija_rev": 18, "fija_av_min": 0, "fija_av_max": 58, "fija_tras": 1}`
- fija #7: `{"ventana": 39, "busca": 2, "busca_atras": 17, "post_bloqueo": 5, "fija_der": 1, "fija_rev": 18, "fija_av_min": 18, "fija_av_max": 39, "fija_tras": 19}`
- fija #13: `{"ventana": 70, "busca": 1, "busca_atras": 14, "busca_fin": 2, "post_forzar": 1, "fija_der": 1, "fija_rev": 20, "fija_av_min": 3, "fija_av_max": 47, "fija_tras": 14}`
- fija #4: `{"ventana": 27, "busca": 7, "busca_atras": 17, "post_bloqueo": 15, "fija_der": 1, "fija_rev": 21, "fija_av_min": 5, "fija_av_max": 58, "fija_tras": 23}`
- fija #11: `{"ventana": 44, "busca": 1, "busca_atras": 8, "post_bloqueo": 3, "post_forzar": 1, "fija_der": 1, "fija_rev": 20, "fija_av_min": 16, "fija_tras": 20}`
- fija #10: `{"ventana": 28, "busca": 3, "busca_atras": 17, "busca_fin": 1, "post_bloqueo": 4, "post_forzar": 1, "fija_der": 1, "fija_rev": 20, "fija_av_min": 13, "fija_av_max": 17, "fija_tras": 5}`
- fija #12: `{"ventana": 63, "busca": 0, "busca_atras": 7, "busca_fin": 4, "post_bloqueo": 1, "post_forzar": 1, "fija_der": 1, "fija_rev": 21, "fija_av_min": 3, "fija_av_max": 46, "fija_tras": 15}`
- fija #15: `{"ventana": 39, "busca": 1, "busca_atras": 3, "busca_fin": 7, "post_bloqueo": 20, "fija_der": 1, "fija_rev": 23, "fija_av_min": 8, "fija_av_max": 25, "fija_tras": 13}`