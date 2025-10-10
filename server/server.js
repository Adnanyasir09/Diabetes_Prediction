import express from "express";
import axios from "axios";
import cors from "cors";

const app = express();
app.use(cors());
app.use(express.json());

const url = `https://render-hosting-se2b.onrender.com`;
const interval = 30000; // 30 seconds

function reloadWebsite() {
  axios
    .get(url)
    .then(() => console.log("✅ Website reloaded successfully"))
    .catch((error) => console.error(`❌ Error: ${error.message}`));
}

setInterval(reloadWebsite, interval);

// Health check route
app.get("/", (req, res) => {
  res.send("Backend keep-alive server is running...");
});

const port = 4000;
app.listen(port, () => console.log(`🚀 Server running on port ${port}`));
