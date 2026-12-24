import { createServer } from "node:http";

const password = process.env.ADMIN_PASSWORD;
if (!password) {
  console.error("ADMIN_PASSWORD is required");
  process.exit(1);
}

const guests = [];

createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");
  res.setHeader("content-type", "text/html; charset=utf-8");
  if (url.pathname === "/join" && url.searchParams.get("name")) {
    guests.push(url.searchParams.get("name"));
    return res.end("You are on the list");
  }
  if (url.pathname === "/admin") {
    if (url.searchParams.get("password") !== password) {
      res.statusCode = 403;
      return res.end("Forbidden");
    }
    res.setHeader("content-type", "application/json");
    return res.end(JSON.stringify(guests));
  }
  res.end('<h1>Join the event</h1><form action="/join"><input name="name" required><button>Join</button></form>');
}).listen(4000, () => console.log("http://localhost:4000"));
