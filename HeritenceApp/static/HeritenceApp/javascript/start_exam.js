let timeLeft = 60;

    const countdown = setInterval(() => {
        document.getElementById("timer").innerText = timeLeft;

        if (timeLeft <= 0) {
            clearInterval(countdown);
            window.location.href = "#";
        }

        timeLeft--;
    }, 1000);


function openAuth() {
    document.getElementById("authOverlay").style.display = "flex";
}

