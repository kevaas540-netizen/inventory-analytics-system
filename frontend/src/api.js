const API_BASE = import.meta.env.VITE_API_BASE || "http://127.0.0.1:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Error inesperado" }));
    throw new Error(error.detail || "Error inesperado");
  }

  if (response.status === 204) {
    return null;
  }

  return response.json();
}

export const api = {
  products: () => request("/products"),
  createProduct: (payload) => request("/products", { method: "POST", body: JSON.stringify(payload) }),
  updateProduct: (id, payload) => request(`/products/${id}`, { method: "PUT", body: JSON.stringify(payload) }),
  deleteProduct: (id) => request(`/products/${id}`, { method: "DELETE" }),
  movements: () => request("/movements?limit=20"),
  createMovement: (payload) => request("/movements", { method: "POST", body: JSON.stringify(payload) }),
  summary: () => request("/analytics/summary"),
  dailySales: () => request("/analytics/sales/daily"),
  topSelling: () => request("/analytics/products/top-selling"),
  heatmap: () => request("/analytics/sales/heatmap"),
  forecast: () => request("/ml/forecast"),
  retrain: () => request("/ml/retrain", { method: "POST" })
};
