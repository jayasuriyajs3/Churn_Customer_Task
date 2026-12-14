const form = document.getElementById("customer-form");
const button = document.getElementById("predict-button");
const result = document.getElementById("result");
const resultTitle = document.getElementById("result-title");
const resultDescription = document.getElementById("result-description");
const resultMark = document.getElementById("result-mark");
const errorMessage = document.getElementById("error-message");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  result.classList.add("hidden");
  errorMessage.classList.add("hidden");

  const formData = new FormData(form);
  const customer = Object.fromEntries(formData.entries());

  // Convert numeric fields from strings into numbers before sending JSON.
  customer.SeniorCitizen = Number(customer.SeniorCitizen);
  customer.tenure = Number(customer.tenure);
  customer.MonthlyCharges = Number(customer.MonthlyCharges);
  customer.TotalCharges = Number(customer.TotalCharges);

  button.disabled = true;
  button.textContent = "Predicting...";

  try {
    // Relative URL means the frontend and FastAPI are served from the same host.
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(customer)
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail ? JSON.stringify(data.detail) : `Request failed (${response.status})`);
    }

    const isChurn = Number(data.prediction) === 1;
    result.classList.toggle("churn", isChurn);
    resultMark.textContent = isChurn ? "!" : "✓";
    resultTitle.textContent = isChurn ? "Customer is likely to churn" : "Customer is unlikely to churn";
    resultDescription.textContent = `Model response: churn = ${data.churn} (prediction = ${data.prediction}).`;
    result.classList.remove("hidden");
  } catch (error) {
    errorMessage.textContent = `Could not get a prediction: ${error.message}. Check that FastAPI is running and that the frontend is served by the same FastAPI application.`;
    errorMessage.classList.remove("hidden");
  } finally {
    button.disabled = false;
    button.innerHTML = 'Predict churn <span aria-hidden="true">→</span>';
  }
});

form.addEventListener("reset", () => {
  result.classList.add("hidden");
  errorMessage.classList.add("hidden");
});
