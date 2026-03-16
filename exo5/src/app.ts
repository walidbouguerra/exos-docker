import express from "express";

const app = express();
const port = 3000;

app.get("/", (req, res) => {
  res.send("Hello from Node TypeScript in Docker!");
});

app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
