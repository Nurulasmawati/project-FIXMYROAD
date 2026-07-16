const API_BASE = `${window.location.origin}/api`;

export async function apiRequest(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers
    },
    ...options
  });

  const payload = await response.json();
  if (!response.ok) throw new Error(payload.message || "Permintaan gagal.");
  return payload.data;
}
