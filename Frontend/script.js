let cart = JSON.parse(localStorage.getItem("cart")) || [];
let total = 0;

function addToCart(name, price) {

    let existing = cart.find(item => item.name === name);

    if (existing) {
        existing.quantity++;
    } else {
        cart.push({ name, price, quantity: 1 });
    }

    saveCart();
}

function saveCart() {
    localStorage.setItem("cart", JSON.stringify(cart));
    alert("Added to Cart!");
}

function loadCart() {

    let cartContainer = document.getElementById("cart-items");
    let totalDisplay = document.getElementById("total");

    if (!cartContainer) return;

    cartContainer.innerHTML = "";
    total = 0;

    cart.forEach((item, index) => {
        total += item.price * item.quantity;

        cartContainer.innerHTML += `
            <div class="cart-row">
                <span>${item.name} (x${item.quantity})</span>
                <span>₹${item.price * item.quantity}</span>
                <button onclick="removeItem(${index})">Remove</button>
            </div>
        `;
    });

    totalDisplay.innerText = total;
}

function removeItem(index) {
    cart.splice(index, 1);
    saveCart();
    loadCart();
}

function addProduct() {
    let name = document.getElementById("pname").value;
    let price = document.getElementById("pprice").value;

    let adminProducts = document.getElementById("admin-products");

    adminProducts.innerHTML += `
        <div class="card">
            <h3>${name}</h3>
            <p>₹${price}</p>
        </div>
    `;
}

loadCart();
