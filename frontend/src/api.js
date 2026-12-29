const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
async function request(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  const token = localStorage.getItem("token");
  if (token) headers.Authorization = `Bearer ${token}`;
  const res = await fetch(API_URL + path, { ...options, headers });
  const data = await res.json().catch(() => null);

  // Sesi login sudah berakhir: bersihkan data login lalu ke halaman login
  if (res.status === 401 && token) {
    localStorage.removeItem("token");
    localStorage.removeItem("kostkit-user");
    window.location.href = "/login";
    throw new Error("Sesi berakhir, silakan login lagi.");
  }

  if (!res.ok) {
    const detail = data?.detail;
    const message = Array.isArray(detail)
      ? detail[0]?.msg || "Data tidak valid"
      : detail;
    throw new Error(message || "Terjadi kesalahan");
  }
  return data;
}

// Ubah bentuk data backend agar cocok dengan tampilan
function normalizeProduct(p) {
  return {
    id: p.id,
    name: p.name,
    description: p.description,
    price: p.price,
    stock: p.stock,
    image: p.image_url,
    condition: p.condition || "New",
    category: p.category?.name || "",
    categoryId: p.category_id,
  };
}

export const api = {
  getProducts: async (q = "", categoryId = "") => {
    const list = await request(
      `/products?q=${encodeURIComponent(q)}${categoryId ? `&category_id=${categoryId}` : ""}`
    );
    return list.map(normalizeProduct);
  },
  getProduct: async (id) => normalizeProduct(await request(`/products/${id}`)),
  createProduct: (body) => request("/products", { method: "POST", body: JSON.stringify(body) }),
  updateProduct: (id, body) =>
    request(`/products/${id}`, { method: "PUT", body: JSON.stringify(body) }),
  deleteProduct: (id) => request(`/products/${id}`, { method: "DELETE" }),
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
  stats: () => request("/admin/stats"),
};