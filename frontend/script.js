
const form = document.getElementById("transactionForm");
const result = document.getElementById("result");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const transaction = {
        id: document.getElementById("transactionId").value,
        amount: Number(document.getElementById("amount").value),
        invoice_amount: Number(document.getElementById("invoiceAmount").value)
    };

    result.textContent = "Submitting transaction...";

    try {
        const response = await fetch("http://127.0.0.1:5000/transaction", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(transaction)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to save transaction");
        }

        result.textContent = data.message;
    } catch (error) {
        result.textContent = "Error: " + error.message;
    }
});
