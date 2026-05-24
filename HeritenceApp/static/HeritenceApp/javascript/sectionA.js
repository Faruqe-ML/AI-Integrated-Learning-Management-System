let optionsButtons = document.querySelectorAll(".option-button");
let optionsBtn = document.querySelectorAll(".option-btn");
let advancedOptionButton = document.querySelectorAll(".adv-option-button");
let fontName = document.getElementById("font-name");
let fontSizeRef = document.getElementById("font-size");
let attempted_count = document.getElementById("attempted-count");

let writingArea = [
    document.getElementById("answer-0"),
    document.getElementById("answer-1"),
    document.getElementById("answer-2"),
    document.getElementById("answer-3")
];

// ---------------- IMPORTANT FIX ----------------
let q0 = document.getElementById("q0");
let q1 = document.getElementById("q1");
let q2 = document.getElementById("q2");
let q3 = document.getElementById("q3");
// -----------------------------------------------

let linkButton = document.getElementById("createLink");
let alignButtons = document.querySelectorAll(".align");
let navButtons = document.querySelectorAll(".btn");
let spacingButtons = document.querySelectorAll(".spacing");
let formatButtons = document.querySelectorAll(".format");
let scriptButtons = document.querySelectorAll(".script");

let ques_no = document.getElementById("ques");
let currentIndex = 0;

optionsBtn[currentIndex].classList.add("active");

const leftArrow = document.getElementById("left-arrow");
const rightArrow = document.getElementById("right-arrow");

let fontList = [
    "Arial",
    "Verdana",
    "Times New Roman",
    "Garamond",
    "Georgia",
    "Courier New",
    "Cursive"
];

const displayArea = document.getElementById("question-text");


// ---------------- CLICK QUESTION BUTTONS ----------------

document.getElementById("btn-1").addEventListener("click", () => {
    currentIndex = 0;
    displayArea.innerHTML = q0.innerHTML;
    ques_no.innerHTML = "Question 1";
    showAnswerBox(0);
});

document.getElementById("btn-2").addEventListener("click", () => {
    currentIndex = 1;
    displayArea.innerHTML = q1.innerHTML;
    ques_no.innerHTML = "Question 2";
    showAnswerBox(1);
});

document.getElementById("btn-3").addEventListener("click", () => {
    currentIndex = 2;
    displayArea.innerHTML = q2.innerHTML;
    ques_no.innerHTML = "Question 3";
    showAnswerBox(2);
});

document.getElementById("btn-4").addEventListener("click", () => {
    currentIndex = 3;
    displayArea.innerHTML = q3.innerHTML;
    ques_no.innerHTML = "Question 4";
    showAnswerBox(3);
});


// ---------------- ATTEMPT COUNT ----------------

function updateattemptedtext() {
    let count = 0;

    writingArea.forEach(box => {
        if (box.innerText.trim().length > 0) {
            count++;
        }
    });

    attempted_count.innerHTML = "Attempted: " + count + "/4";
}

writingArea.forEach(box => {
    box.addEventListener("keyup", updateattemptedtext);
});


// ---------------- ARROWS ----------------

leftArrow.addEventListener("click", () => {

    optionsBtn[currentIndex].classList.remove("active");

    currentIndex = (currentIndex - 1 + optionsBtn.length) % optionsBtn.length;

    optionsBtn[currentIndex].classList.add("active");

    displayArea.innerHTML = document.getElementById("q" + currentIndex).innerHTML;
    ques_no.innerHTML = "Question " + (currentIndex + 1);
    showAnswerBox(currentIndex);
});

rightArrow.addEventListener("click", () => {

    optionsBtn[currentIndex].classList.remove("active");

    currentIndex = (currentIndex + 1) % optionsBtn.length;

    optionsBtn[currentIndex].classList.add("active");

    displayArea.innerHTML = document.getElementById("q" + currentIndex).innerHTML;
    ques_no.innerHTML = "Question " + (currentIndex + 1);
    showAnswerBox(currentIndex);
});


// ---------------- ACTIVE CLASS ----------------

optionsBtn.forEach((btn, index) => {
    btn.addEventListener("click", () => {

        // remove active from all
        optionsBtn.forEach(b => b.classList.remove("active"));

        // set active only on clicked button
        btn.classList.add("active");

        // update current index
        currentIndex = index;
        console.log(currentIndex)
        // update display area (same as right arrow)
        displayArea.innerHTML = document.getElementById("q" + currentIndex).innerHTML;

        // update question no.
        ques_no.innerHTML = "Question " + (currentIndex + 1);

        // show correct answer box
        showAnswerBox(currentIndex);
    });
});

// ---------------- SAVE / RESTORE TEXT SELECTION ----------------

let savedSelection;

const saveSelection = () => {
    try {
        savedSelection = window.getSelection().getRangeAt(0);
    } catch (e) {}
};

const restoreSelection = () => {
    if (savedSelection) {
        let selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(savedSelection);
    }
};

document.querySelectorAll(".answer-box").forEach(box => {
    box.addEventListener("keyup", saveSelection);
});


// ---------------- CLEAR TEXT BUTTON ----------------

document.getElementById("clear-text-btn").addEventListener("click", () => {
    if (confirm("Are you sure you want to clear this response?")) {
        writingArea[currentIndex].innerHTML = "";
        updateattemptedtext();

    }
});



linkButton.addEventListener("click", () => {
    let userLink = prompt("Enter a URL");
    if (!userLink) return;

    if (!/http/i.test(userLink)) {
        userLink = "http://" + userLink;
    }

    modifyText("createLink", false, userLink);
});


// ---------------- HIGHLIGHT BUTTONS ----------------

const highlighter = (className, needsRemoval) => {
    className.forEach((button) => {
        button.addEventListener("click", () => {

            if (needsRemoval) {
            console.log("hello");
                let alreadyActive = button.classList.contains("active");
                highlighterRemover(className);
                if (!alreadyActive) button.classList.add("active")
}
            else {
                button.classList.toggle("active");
            }
        });
    });
};

const highlighterRemover = (className) => {
    className.forEach((button) => button.classList.remove("active"));
};

// ---------------- TEXT FORMAT ----------------

const modifyText = (command, defaultUi, value) => {
    document.execCommand(command, defaultUi, value);
};

optionsButtons.forEach((button) => {
    button.addEventListener("click", () => {
        modifyText(button.id, false, null);
    });
});


advancedOptionButton.forEach((button) => {
    button.addEventListener("change", () => {

        writingArea[currentIndex].focus();
        restoreSelection();

        if (button.id === "foreColor") {
            document.execCommand("foreColor", false, button.value);
            return;
        }

        if (button.id === "backColor") {
            document.execCommand("hiliteColor", false, button.value);
            return;
        }

        modifyText(button.id, false, button.value);
    });
});
// ---------------- SHOW CORRECT ANSWER BOX ----------------

function showAnswerBox(index) {
    writingArea.forEach((box, i) => {
        box.style.display = (i === index) ? "block" : "none";
        updateWordCount();
    });
}
//--------------------word count----------------------

function updateWordCount() {
    let text = writingArea[currentIndex].innerText.trim();

    // split by spaces/newline, filter empty values
    let words = text.length > 0 ? text.split(/\s+/).filter(w => w.length > 0) : [];

    document.getElementById("word-count").innerHTML = "Words: " + words.length;
}

writingArea.forEach(box => {
    box.addEventListener("keyup", () => {
        updateWordCount();
    });
});


// ---------------- INITIALIZER ----------------

const initializer = () => {

    highlighter(alignButtons, true);
    highlighter(spacingButtons, true);
    highlighter(formatButtons, false);
    highlighter(scriptButtons, true);
    highlighter(navButtons, true);

    fontList.forEach((value) => {
        let option = document.createElement("option");
        option.value = value;
        option.innerHTML = value;
        fontName.appendChild(option);
    });

    for (let i = 1; i <= 20; i++) {
        let option = document.createElement("option");
        option.value = i;
        option.innerHTML = i;
        fontSizeRef.appendChild(option);
    }

    fontSizeRef.value = 3;

    showAnswerBox(0);
};

window.onload = initializer;




