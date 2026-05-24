let stream = null;
    let video = document.getElementById("camera");
    let canvas = document.createElement("canvas");
    let defaultImage = document.getElementById("defaultImg");
    let faceImageInput = document.getElementById("faceImageData");
    let captureBtn = document.getElementById("captureBtn");
    let cameraButtons = document.getElementById("cameraButtons");
    let captureStatus = document.getElementById("captureStatus");
    let loginForm = document.getElementById("loginForm");
    let loginType = document.getElementById("loginType");

    function getCSRFToken() {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, 'csrftoken'.length + 1) === ('csrftoken=')) {
                    cookieValue = decodeURIComponent(cookie.substring('csrftoken'.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    function setActiveModeButton(mode) {
        document.getElementById('emailModeBtn').classList.remove('active');
        document.getElementById('otpModeBtn').classList.remove('active');
        document.getElementById('faceModeBtn').classList.remove('active');

        if (mode === 'email') document.getElementById('emailModeBtn').classList.add('active');
        else if (mode === 'otp') document.getElementById('otpModeBtn').classList.add('active');
        else if (mode === 'face') document.getElementById('faceModeBtn').classList.add('active');
    }

    function showMode(mode) {
        loginType.value = mode;
        setActiveModeButton(mode);

        document.getElementById("emailBox").style.display = "none";
        document.getElementById("otpBox").style.display = "none";
        stopCamera();

        if (mode === "email") {
            document.getElementById("emailBox").style.display = "block";
            defaultImage.style.display = "block";
            video.style.display = "none";
            cameraButtons.style.display = "none";
            captureStatus.style.display = "none";
            faceImageInput.value = "";
        }

        if (mode === "otp") {
            document.getElementById("otpBox").style.display = "block";
            defaultImage.style.display = "block";
            video.style.display = "none";
            cameraButtons.style.display = "none";
            captureStatus.style.display = "none";
            faceImageInput.value = "";
        }

        if (mode === "face") {
            document.getElementById("emailBox").style.display = "none";
            document.getElementById("otpBox").style.display = "none";
            defaultImage.style.display = "none";
            video.style.display = "block";
            cameraButtons.style.display = "flex";
            captureStatus.style.display = "block";
            captureStatus.innerHTML = "<i class='fas fa-camera'></i> Position your face and click Capture";
            captureStatus.style.color = "#cbd5e1";
            faceImageInput.value = "";
            startCamera();
        }
    }

    function startCamera() {
        navigator.mediaDevices.getUserMedia({ video: true })
            .then(s => {
                stream = s;
                video.srcObject = stream;
                video.play();
            })
            .catch(err => {
                console.error("Camera error:", err);
                alert("Camera access denied. Please allow camera permissions.");
                showMode('email');
            });
    }

    function stopCamera() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            stream = null;
            video.srcObject = null;
        }
    }

    async function captureAndLogin() {
        if (!video.srcObject || video.readyState !== 4) {
            captureStatus.innerHTML = "⚠️ Please wait for camera to initialize";
            captureStatus.style.color = "#dc2626";
            return;
        }

        const csrfInput = document.querySelector('[name=csrfmiddlewaretoken]');
        if (!csrfInput || !csrfInput.value) {
            captureStatus.innerHTML = "❌ Security error. Please refresh the page.";
            captureStatus.style.color = "#dc2626";
            captureBtn.disabled = false;
            captureBtn.innerHTML = '<i class="fas fa-camera"></i> Capture & Login';
            return;
        }

        captureBtn.disabled = true;
        captureBtn.innerHTML = '<span class="loading-spinner"></span> Verifying...';
        captureStatus.innerHTML = "🔍 Analyzing face...";
        captureStatus.style.color = "#f97316";

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        let ctx = canvas.getContext('2d');
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

        let imageData = canvas.toDataURL('image/jpeg', 0.8);
        faceImageInput.value = imageData;
        loginType.value = 'face';

        const existingTimestamp = document.querySelector('[name=timestamp]');
        if (existingTimestamp) existingTimestamp.remove();

        const timestampInput = document.createElement('input');
        timestampInput.type = 'hidden';
        timestampInput.name = 'timestamp';
        timestampInput.value = Date.now();
        loginForm.appendChild(timestampInput);

        loginForm.submit();
    }

    if (captureBtn) {
        captureBtn.addEventListener("click", captureAndLogin);
    }

    window.addEventListener("beforeunload", function() {
        stopCamera();
    });
