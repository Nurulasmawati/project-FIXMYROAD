export const AUTH_KEY = "fixmyroad_current_user_v1";
export const STORAGE_KEY = "fixmyroad_reports_v1";
export const REGISTERED_ACCOUNTS_KEY = "fixmyroad_registered_accounts_v1";

export function readJson(key, fallback) {
  const saved = localStorage.getItem(key);
  if (!saved) return fallback;

  try {
    return JSON.parse(saved);
  } catch {
    return fallback;
  }
}

export function writeJson(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}
