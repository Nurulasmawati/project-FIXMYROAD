const path = require("path");

const ROOT = path.resolve(__dirname, "../..");

module.exports = {
  root: ROOT,
  frontendRoot: path.join(ROOT, "frontend"),
  dataDir: path.join(ROOT, "database"),
  dataFile: path.join(ROOT, "database", "fixmyroad-data.json")
};
