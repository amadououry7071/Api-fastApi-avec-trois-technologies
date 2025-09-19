import express from "express";
import bodyParser from "body-parser";
import axios from "axios";

const app = express();
app.use(bodyParser.json());

app.post("/stepA", async (req, res) => {
  let { message } = req.body;

  // Transformation : majuscule
  const uppercase = message.toUpperCase();

  // Envoyer au Service B avec uppercase
  const response = await axios.post("http://127.0.0.1:9002/stepB", {
    message: uppercase,
    uppercase: uppercase
  });

  res.json(response.data); // retour final au Gateway
});

app.listen(9001, () => {
  console.log("Service A running on http://127.0.0.1:9001");
});
