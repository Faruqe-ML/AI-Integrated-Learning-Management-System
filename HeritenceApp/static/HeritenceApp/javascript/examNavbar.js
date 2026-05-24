let secLeft = 60;
    let minLeft = 59;
    let hrLeft = 01;

    const countdown = setInterval(() => {
        document.getElementById("timer_sec").innerText = secLeft;
        document.getElementById("timer_min").innerText = minLeft;
        document.getElementById("timer_hr").innerText = hrLeft;

        if (secLeft == 0) {
            secLeft = 59;
            minLeft--;
        }
        if (minLeft == 0) {

            minLeft == 59;
            hrLeft--
        }

        secLeft--;


    }, 1000);
