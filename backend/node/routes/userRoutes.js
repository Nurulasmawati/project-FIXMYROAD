const { sendJson } = require("../utils/http");
const { readData } = require("../data/store");

async function handleUserRoutes(request, response, url) {
  if (request.method === "GET" && url.pathname === "/api/users") {
    const users = readData().users.map(({ password, ...user }) => user);
    sendJson(response, 200, { data: users });
    return true;
  }

  return false;
}

module.exports = {
  handleUserRoutes
};
