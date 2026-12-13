
import { useState } from "react";
import "./App.css";

function calculateTotal(price, quantity) {
  const total = price * quantity; // INTENTIONAL BUG
  return total;
}

function ShoppingCart() {
  const [quantity, setQuantity] = useState(3);

  const price = 50000;

  function handleCalculate() {
    const total = calculateTotal(price, quantity);
    alert(`Your total is ₹${total.toLocaleString("en-IN")}`);
  }

  return (
    <div className="cart">
      <h1>Shopping Cart</h1>
      <p>Product: Laptop</p>
      <p>Price: ₹{price.toLocaleString("en-IN")}</p>

      <label>Quantity: </label>
      <input
        type="number"
        min="1"
        value={quantity}
        onChange={(e) => setQuantity(Number(e.target.value))}
      />

      <button onClick={handleCalculate}>
        Calculate Total
      </button>
    </div>
  );
}

export default function App() {
  return (
    <main>
      <ShoppingCart />
    </main>
  );
}
