<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Important Question 💖</title>

<style>
    body {
        margin: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #ffb6c1, #ffe6f0);
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        overflow: hidden;
    }

    .card {
        background: white;
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        width: 300px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }

    h1 {
        color: #cc0066;
    }

    button {
        font-size: 18px;
        padding: 10px 20px;
        margin: 10px;
        border: none;
        border-radius: 12px;
        cursor: pointer;
    }

    #yes {
        background: #ff66b2;
        color: white;
    }

    #no {
        background: #999;
        color: white;
        position: absolute;
    }

    .heart {
        position: absolute;
        font-size: 20px;
        animation: floatUp 2s linear forwards;
    }

    @keyframes floatUp {
        from { transform: translateY(0); opacity: 1; }
        to { transform: translateY(-150px); opacity: 0; }
    }
</style>
</head>

<body>

<div class="card">
    <h1>Do you love me? 💕</h1>
    <button id="yes">YES 😍</button>
</div>

<button id="no">NO 😒</button>

<script>
    const noBtn = document.getElementById("no");
    const yesBtn = document.getElementById("yes");

    noBtn.style.left = "50%";
    noBtn.style.top = "70%";

    noBtn.addEventListener("mouseover", moveNo);
    noBtn.addEventListener("click", moveNo);

    function moveNo() {
        const x = Math.random() * (window.innerWidth - 100);
        const y = Math.random() * (window.innerHeight - 50);
        noBtn.style.left = x + "px";
        noBtn.style.top = y + "px";
    }

    yesBtn.addEventListener("click", () => {
        alert("AWWW 🥰💖\nI KNEW IT!!!");

        for (let i = 0; i < 15; i++) {
            createHeart();
        }
    });

    function createHeart() {
        const heart = document.createElement("div");
        heart.className = "heart";
        heart.innerText = "💖";
        heart.style.left = Math.random() * window.innerWidth + "px";
        heart.style.top = "80%";
        document.body.appendChild(heart);

        setTimeout(() => heart.remove(), 2000);
    }
</script>

</body>
</html>
