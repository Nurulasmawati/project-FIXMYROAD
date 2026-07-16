const { readBody, sendJson } = require("../utils/http");
const { readData, writeData } = require("../data/store");
const { roleLabels } = require("../data/seeds");

async function handleAuthRoutes(request, response, url) {
  if (request.method === "POST" && url.pathname === "/api/auth/login") {
    const payload = await readBody(request);
    const data = readData();
    const email = String(payload.email || "").trim().toLowerCase();
    const loginPassword = String(payload.password || "");
    const account = data.users.find((item) => item.email.toLowerCase() === email && item.password === loginPassword);

    if (!account) {
      sendJson(response, 401, { message: "Email atau password salah." });
      return true;
    }

    const { password, ...user } = account;
    sendJson(response, 200, { data: user });
    return true;
  }

  if (request.method === "POST" && url.pathname === "/api/auth/register") {
    const payload = await readBody(request);
    const required = ["name", "email", "password", "role"];
    const missing = required.some((field) => !String(payload[field] || "").trim());

    if (missing) {
      sendJson(response, 422, { message: "Data pendaftaran belum lengkap." });
      return true;
    }

    if (payload.role !== "citizen") {
      sendJson(response, 422, { message: "Pendaftaran hanya tersedia untuk warga pelapor." });
      return true;
    }

    const data = readData();
    if (data.users.some((item) => item.email.toLowerCase() === payload.email.toLowerCase())) {
      sendJson(response, 409, { message: "Email sudah terdaftar." });
      return true;
    }

    const user = {
      name: payload.name.trim(),
      email: payload.email.trim().toLowerCase(),
      password: payload.password,
      role: payload.role,
      roleLabel: roleLabels[payload.role]
    };

    data.users.push(user);
    writeData(data);

    const { password, ...publicUser } = user;
    sendJson(response, 201, { data: publicUser });
    return true;
  }

  return false;
}

module.exports = {
  handleAuthRoutes
};
