/* Position based spheres: gravity, a box, static boxes, static rods along y (pegs). Built on first use by phys.py. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int n; float *x, *v, *r; float lo[3], hi[3]; int nb; float *b; int nc; float *c; } W;
static void contact(float *p, const float *o, float nx, float ny, float nz, float d, float mu) {  /* push out by d, then rub */
  p[0] += nx * d; p[1] += ny * d; p[2] += nz * d;
  float dx = p[0] - o[0], dy = p[1] - o[1], dz = p[2] - o[2], k = dx * nx + dy * ny + dz * nz; dx -= k * nx; dy -= k * ny; dz -= k * nz;
  float t = sqrtf(dx * dx + dy * dy + dz * dz), m = mu * d; float s = t < m || t < 1e-9f ? 1.f : m / t; p[0] -= dx * s; p[1] -= dy * s; p[2] -= dz * s; }
void run(int n, float *x, float *v, const float *r, const float *acc, const float *lo, const float *hi, int nb, const float *b, int nc, const float *c,
         float dt, int sub, int it, float g, float mu, float rest, float damp, float zfree) {
  float h = dt / sub, R = 0; for (int i = 0; i < n; i++) if (r[i] > R) R = r[i];
  float cs = 2.02f * R; int gx = (int)((hi[0] - lo[0]) / cs) + 3, gy = (int)((hi[1] - lo[1]) / cs) + 3, gz = (int)((hi[2] - lo[2]) / cs) + 3; long G = (long)gx * gy * gz;
  int *hd = malloc(G * sizeof(int)), *nx_ = malloc(n * sizeof(int)), *ce = malloc(n * sizeof(int)); float *p = malloc(n * 12), *nr = calloc(n, 12);
  for (int s = 0; s < sub; s++) {
    for (int i = 0; i < n; i++) { float *V = v + 3 * i; V[0] += acc[3 * i] * h; V[1] += acc[3 * i + 1] * h; V[2] += (acc[3 * i + 2] - g) * h; for (int k = 0; k < 3; k++) p[3 * i + k] = x[3 * i + k] + V[k] * h; }
    for (long q = 0; q < G; q++) hd[q] = -1;
    for (int i = 0; i < n; i++) { int a = (int)((p[3 * i] - lo[0]) / cs) + 1, e = (int)((p[3 * i + 1] - lo[1]) / cs) + 1, f = (int)((p[3 * i + 2] - lo[2]) / cs) + 1;
      a = a < 0 ? 0 : a >= gx ? gx - 1 : a; e = e < 0 ? 0 : e >= gy ? gy - 1 : e; f = f < 0 ? 0 : f >= gz ? gz - 1 : f; int q = (f * gy + e) * gx + a; ce[i] = q; nx_[i] = hd[q]; hd[q] = i; }
    memset(nr, 0, n * 12);
    for (int k = 0; k < it; k++) for (int i = 0; i < n; i++) {
      float *P = p + 3 * i; int q = ce[i], a = q % gx, e = q / gx % gy, f = q / gx / gy;
      for (int F = f - (f > 0); F <= f + 1 && F < gz; F++) for (int E = e - (e > 0); E <= e + 1 && E < gy; E++) for (int A = a - (a > 0); A <= a + 1 && A < gx; A++)
        for (int j = hd[(F * gy + E) * gx + A]; j >= 0; j = nx_[j]) if (j < i && (P[2] < zfree || p[3 * j + 2] < zfree)) {
          float *Q = p + 3 * j, dx = P[0] - Q[0], dy = P[1] - Q[1], dz = P[2] - Q[2], m = r[i] + r[j], d2 = dx * dx + dy * dy + dz * dz;
          if (d2 < m * m && d2 > 1e-12f) { float d = sqrtf(d2), w = (m - d) * .5f; dx /= d; dy /= d; dz /= d; contact(P, x + 3 * i, dx, dy, dz, w, mu); contact(Q, x + 3 * j, -dx, -dy, -dz, w, mu); } }
      for (int u = 0; u < 3; u++) { float d = lo[u] + r[i] - P[u]; float z[3] = {0, 0, 0}; if (d > 0) { z[u] = 1; contact(P, x + 3 * i, z[0], z[1], z[2], d, mu); if (!k) nr[3 * i + u] = 1; } d = P[u] + r[i] - hi[u]; if (d > 0 && u < 2) { z[u] = -1; contact(P, x + 3 * i, z[0], z[1], z[2], d, mu); } }
      for (int j = 0; j < nb; j++) { const float *B = b + 6 * j; float q_[3], d2 = 0; for (int u = 0; u < 3; u++) { float t = P[u] - B[u]; float cl = t < -B[3 + u] ? -B[3 + u] : t > B[3 + u] ? B[3 + u] : t; q_[u] = t - cl; d2 += q_[u] * q_[u]; }
        if (d2 > 1e-12f) { if (d2 < r[i] * r[i]) { float d = sqrtf(d2); contact(P, x + 3 * i, q_[0] / d, q_[1] / d, q_[2] / d, r[i] - d, mu); } }
        else { int bu = 0; float bd = 1e9; for (int u = 0; u < 3; u++) { float t = B[3 + u] - fabsf(P[u] - B[u]); if (t < bd) { bd = t; bu = u; } } P[bu] += (P[bu] > B[bu] ? 1 : -1) * (bd + r[i]); } }
      for (int j = 0; j < nc; j++) { const float *C = c + 3 * j; float dx = P[0] - C[0], dz = P[2] - C[1], m = r[i] + C[2], d2 = dx * dx + dz * dz; if (d2 < m * m && d2 > 1e-12f) { float d = sqrtf(d2); contact(P, x + 3 * i, dx / d, 0, dz / d, m - d, mu * .3f); nr[3 * i] = dx / d; nr[3 * i + 1] = 0; nr[3 * i + 2] = dz / d; } }
    }
    for (int i = 0; i < n; i++) { float *V = v + 3 * i, o = V[0] * nr[3 * i] + V[1] * nr[3 * i + 1] + V[2] * nr[3 * i + 2], w = 0; for (int k = 0; k < 3; k++) { V[k] = (p[3 * i + k] - x[3 * i + k]) / h * damp; x[3 * i + k] = p[3 * i + k]; w += V[k] * nr[3 * i + k]; }
      if (o < -.25f) { float add = -rest * o - w; if (add > 0) for (int k = 0; k < 3; k++) V[k] += add * nr[3 * i + k]; }
      float s2 = V[0] * V[0] + V[1] * V[1] + V[2] * V[2]; if (s2 > 400) { float q = 20 / sqrtf(s2); for (int k = 0; k < 3; k++) V[k] *= q; } }
  }
  free(hd); free(nx_); free(ce); free(p); free(nr); }
