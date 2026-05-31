// ===== Copy =====
function copyKey(id){
    let text = document.getElementById(id).value;
    navigator.clipboard.writeText(text);
    alert("Copied!");
}

function copyText(){
    let text = document.getElementById("res").innerText;
    navigator.clipboard.writeText(text);
    alert("Copied!");
}

// ===== Hide Result =====
function hideResult(){
    let box = document.getElementById("resultBox");
    if(box){
        box.style.display = "none";
    }
}

// ===== RSA (Asymmetric) =====
function setMode(mode){
    document.getElementById("actionInput").value = mode;

    let encBtn = document.getElementById("encBtn");
    let decBtn = document.getElementById("decBtn");
    let input = document.getElementById("mainText");

    encBtn.classList.remove("active-mode");
    decBtn.classList.remove("active-mode");

    if(mode === "encrypt"){
        document.getElementById("pubBox").style.display = "block";
        document.getElementById("privBox").style.display = "none";
        encBtn.classList.add("active-mode");
        input.placeholder = "Enter Message to Encrypt";
    } else {
        document.getElementById("pubBox").style.display = "none";
        document.getElementById("privBox").style.display = "block";
        decBtn.classList.add("active-mode");
        input.placeholder = "Enter Ciphertext to Decrypt";
    }

    hideResult();
}

function validateMode(){
    let action = document.getElementById("actionInput").value;
    if(!action){
        alert("Please select Encrypt or Decrypt first");
        return false;
    }
    return true;
}

// ===== Symmetric =====
function setSymmetricMode(mode){
    document.getElementById("actionInput").value = mode;

    let encBtn = document.getElementById("encBtn");
    let decBtn = document.getElementById("decBtn");
    let input = document.getElementById("mainText");

    encBtn.classList.remove("active-mode");
    decBtn.classList.remove("active-mode");

    if(mode === "encrypt"){
        encBtn.classList.add("active-mode");
        input.placeholder = "Enter Plaintext to Encrypt";
    } else {
        decBtn.classList.add("active-mode");
        input.placeholder = "Enter Ciphertext to Decrypt";
    }

    hideResult();
}

function setAlgo(algo, el){
    document.getElementById("algo").value = algo;

    const badge = document.getElementById("selectedAlgo");
    badge.style.display = "inline-block";
    badge.innerText = algo.toUpperCase();

    let buttons = document.querySelectorAll("#algoBox button");
    buttons.forEach(btn => btn.classList.remove("active-mode"));

    el.classList.add("active-mode");

    hideResult();
}

function validateSymmetric(){
    let action = document.getElementById("actionInput").value;
    let algo = document.getElementById("algo").value;

    if(!action){
        alert("Choose Encrypt or Decrypt first");
        return false;
    }

    if(!algo){
        alert("Choose Algorithm first");
        return false;
    }

    return true;
}

// ===== Encoding =====
let currentMode = "";
let currentType = "";

function setEncodingMode(mode){
    currentMode = mode;

    document.getElementById("typeBox").style.display = "block";

    let encBtn = document.getElementById("encBtn");
    let decBtn = document.getElementById("decBtn");

    encBtn.classList.remove("active-mode");
    decBtn.classList.remove("active-mode");

    if(mode === "encode"){
        encBtn.classList.add("active-mode");
        document.getElementById("mainText").placeholder = "Enter text to encode";
    } else {
        decBtn.classList.add("active-mode");
        document.getElementById("mainText").placeholder = "Enter text to decode";
    }

    hideResult();
}

function setEncodingType(type, el){
    currentType = type;

    let action = type + "_" + currentMode;
    document.getElementById("actionInput").value = action;

    let buttons = document.querySelectorAll("#typeBox button");
    buttons.forEach(btn => btn.classList.remove("active-mode"));

    el.classList.add("active-mode");

    hideResult();
}

function validateEncoding(){
    if(!currentMode){
        alert("Choose Encode or Decode first");
        return false;
    }

    if(!currentType){
        alert("Choose encoding type");
        return false;
    }

    return true;
}

// ===== Hashing =====
let currentHash = "";

function setHashType(type, el){
    currentHash = type;

    document.getElementById("actionInput").value = type;

    let buttons = document.querySelectorAll("#hashBox button");
    buttons.forEach(btn => btn.classList.remove("active-mode"));

    el.classList.add("active-mode");

    hideResult();
}

function validateHash(){
    if(!currentHash){
        alert("Please choose hash type first");
        return false;
    }
    return true;
}