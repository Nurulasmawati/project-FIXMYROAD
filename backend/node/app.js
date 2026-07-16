const http = require("http");
const { ensureDataFile } = require("./data/store");
const { sendJson } = require("./utils/http");
const { handleAuthRoutes } = require("./routes/authRoutes");
const { handleUserRoutes } = require("./routes/userRoutes");
const { handleReportRoutes } = require("./routes/reportRoutes");
const { serveStatic } = require("./routes/staticRoutes");

async function handleApi(request, response) {
  const url = new URL(request.url, `http://${request.headers.host}`);
  const handled = await handleAuthRoutes(request, response, url)
    || await handleUserRoutes(request, response, url)
    || await handleReportRoutes(request, response, url);

  if (!handled) {
    sendJson(response, 404, { message: "Endpoint tidak ditemukan." });
  }
}

function createServer() {
  ensureDataFile();

  return http.createServer(async (request, response) => {
    try {
      if (request.url.startsWith("/api/")) {
        await handleApi(request, response);
        return;
      }

      serveStatic(request, response);
    } catch (error) {
      sendJson(response, 500, { message: error.message || "Server error." });
    }
  });
}

module.exports = {
  createServer
};
