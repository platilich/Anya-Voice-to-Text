let suggestion_plus = document.getElementById('suggestion_plus');
let issued_plus = document.getElementById('issued_plus');



document.addEventListener('DOMContentLoaded', async function() {
    issued_plus.style.display = 'none';


    const response = await fetch('/api/me', {
        headers: {
            'X-Telegram-Init-Data': app.initData
        }
    })

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || 'Error during loading profile');
    }

    const user = result.user;

    let user_have_subscribe = user.subscribe_status;


    if (user_have_subscribe) {
        suggestion_plus.style.display = 'none';
        issued_plus.style.display = 'block';
    }

    else {
        issued_plus.style.display = 'none';
        suggestion_plus.style.display = 'block';
    }


})