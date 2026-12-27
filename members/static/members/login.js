const USER_ID = document.getElementById("username");
const PASSWORD = document.getElementById("password");
const SUBMIT = document.getElementById("submit");
const SHOW = document.getElementById("show");


SHOW.addEventListener('click', () => {
    PASSWORD.setAttribute('type', 'text');
    setTimeout(() => {
        PASSWORD.setAttribute('type', 'password');
    }, 3000);
})

function validUsername(username) {
    if (typeof username !== 'string') return false;

    const trimmed = username.trim();

    if (trimmed.length < 3 || trimmed.length > 20) return false;

    const usernameRegex = /^[a-zA-Z0-9](?:[a-zA-Z0-9]|[-_](?=[a-zA-Z0-9])){1,18}[a-zA-Z0-9]$/;

    return usernameRegex.test(trimmed);
}

function validPassword(password) {
    if (typeof password !== 'string') {
        return { isValid: false, errors: ['Password must be a string.'] };
    }

    const errors = [];

    if (password.length < 8) {
        errors.push('Password must be at least 8 characters long.');
    }
    if (password.length > 128) {
        errors.push('Password must not exceed 128 characters.');
    }
    if (!/[a-z]/.test(password)) {
        errors.push('Must contain at least one lowercase letter.');
    }
    if (!/[A-Z]/.test(password)) {
        errors.push('Must contain at least one uppercase letter.');
    }
    if (!/\d/.test(password)) {
        errors.push('Must contain at least one number.');
    }
    if (!/[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?~`]/.test(password)) {
        errors.push('Must contain at least one special character.');
    }

    return {
        isValid: errors.length === 0,
        errors
    };
}

function validEmail(email) {
    if (typeof email !== 'string') return false;

    const emailRegex = /^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)+$/;

    return emailRegex.test(email.trim());
}

SUBMIT.addEventListener('click', () => {
    let username = USER_ID.value;
    let password = PASSWORD.value;
    let check = true;

    if (!validEmail(username) && !validUsername(username)) {
        document.getElementById('warning1').style.visibility = 'visible';
        check = false;
    }
    else {
        document.getElementById('warning1').style.visibility = 'hidden';
    }

    if (!validPassword(password)) {
        document.getElementById('warning2').style.visibility = 'visible';
        check = false;
    }
    else {
        document.getElementById('warning2').style.visibility = 'hidden';
    }

    if (check) {
        fetch('/login_user/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({
                Username: username,
                Password: password,
            })
        })
            .then(response => response.json())
            .then(data => {
                console.log(data);
                if (data.status === 'Success') {
                    window.location.href = '/';
                }
                else {
                    alert(data.message);
                }
            })
            .catch(err => {
                console.error('ERROR', err);
                alert(err.message);
            })
    }
})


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
