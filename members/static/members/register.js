const FULL_NAME = document.getElementById("fullname");
const EMAIL = document.getElementById("email");
const USERNAME = document.getElementById("username");
const PASSWORD = document.getElementById("id_password1");
const CPASSWORD = document.getElementById("id_password2");
const SUBMIT = document.getElementById("submit");
const SHOW = document.getElementById("show");

let fullname = "";
let email = "";
let username = "";
let password = "";
let cpassword = "";
let check = true;
let detail = [];

if (SHOW && PASSWORD && CPASSWORD) {
    SHOW.addEventListener('click', () => {
        PASSWORD.setAttribute('type', 'text');
        CPASSWORD.setAttribute('type', 'text');
        setTimeout(() => {
            PASSWORD.setAttribute('type', 'password');
            CPASSWORD.setAttribute('type', 'password');
        }, 5000);
    })
}


function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}