const API_URL = "http://127.0.0.1:8000";

async function request(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  const token = localStorage.getItem("token");
  if (token) headers.Authorization = `Bearer ${token}`;
  const res = await fetch(API_URL + path, { ...options, headers });
  const data = await res.json().catch(() => null);
  if (!res.ok) throw new Error(data?.detail || "Terjadi kesalahan");
  return data;
}

export const api = {
  getProducts: (q = "", categoryId = "") =>
    request(`/products?q=${encodeURIComponent(q)}${categoryId ? `&category_id=${categoryId}` : ""}`),
  getProduct: (id) => request(`/products/${id}`),
  getCategories: () => request("/categories"),
  register: (body) => request("/register", { method: "POST", body: JSON.stringify(body) }),
  login: async (email, password) => {
    const form = new URLSearchParams({ username: email, password });
    const res = await fetch(API_URL + "/login", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: form,
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data?.detail || "Login gagal");
    localStorage.setItem("token", data.access_token);
    return data;
  },
  me: () => request("/me"),
  createOrder: (body) => request("/orders", { method: "POST", body: JSON.stringify(body) }),
  payOrder: (id) => request(`/orders/${id}/pay`, { method: "POST" }),
  myOrders: () => request("/orders/me"),
  allOrders: () => request("/orders"),
  updateOrderStatus: (id, status) =>
    request(`/orders/${id}/status`, { method: "PUT", body: JSON.stringify({ status }) }),
  summary: () => request("/admin/summary"),
};