console.log("register.js loaded successfully");
function initCamera() {

    const captureBtn = document.getElementById("capture-button");
    const doneBtn = document.getElementById("done-button");
    const video = document.getElementById("video");
    const defaultImage = document.getElementById("default-image");
    const canvas = document.getElementById("canvas");
    const imageDataInput = document.getElementById("image-data");

    // 🔥 DEBUG CHECK (IMPORTANT)
    if (!captureBtn) {
        console.log("Capture button NOT found");
        return;
    }

    let stream = null;
    let isCameraOpen = false;
    let isCaptured = false;

    captureBtn.onclick = async function () {

        console.log("Capture clicked"); // 🔥 DEBUG

        if (!isCameraOpen && !isCaptured) {
            try {
                stream = await navigator.mediaDevices.getUserMedia({ video: true });
                video.srcObject = stream;

                video.style.display = "block";
                defaultImage.style.display = "none";

                captureBtn.innerText = "📷 Take Photo";
                isCameraOpen = true;

            } catch (e) {
                alert("Camera error: " + e.message);
            }
            return;
        }

        if (isCameraOpen && !isCaptured) {

            const ctx = canvas.getContext("2d");

            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;

            ctx.drawImage(video, 0, 0);

            const image = canvas.toDataURL("image/jpeg", 0.7);

            if (stream) {
                stream.getTracks().forEach(t => t.stop());
            }

            defaultImage.src = image;
            defaultImage.style.display = "block";
            video.style.display = "none";

            imageDataInput.value = image;

            captureBtn.innerText = "🔄 Retake";
            doneBtn.style.display = "block";

            isCameraOpen = false;
            isCaptured = true;
        }
    };

    doneBtn.onclick = function () {
        alert("Image confirmed!");
        doneBtn.style.display = "none";
        captureBtn.innerText = "📸 Capture";
    };
}

document.addEventListener("DOMContentLoaded", function () {
    initCamera();
});