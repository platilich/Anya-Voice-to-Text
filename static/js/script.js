let app = window.Telegram?.WebApp; // получаем данные от телеграм

let seconds_balance = document.getElementById('seconds_balance')
let registered = document.getElementById('registered')


plus_status = document.getElementById('plus_status')
plus_elements = document.querySelectorAll('.plus_label')


label_name = document.getElementById('name')

nickname = document.getElementById('nickname')
nickname_elements = document.querySelectorAll('.nickname_label')

async function loadProfile() {
    app?.ready(); // если внутри то продолжаем работу
    app?.expand(); // доступная высота



    if (!app?.initData) { // проверка на запуск внутри телеграмм
        console.log('Opening the app is only possible in Telegram.')
        document.querySelector('body').style.display = 'none';
        alert('Opening the app is only possible in Telegram.')
        return;
    }

    const response = await fetch('/api/me/', {
        headers: {
                'X-Telegram-Init-Data': app.initData
        }
    })

    const result = await response.json()

    if (!response.ok) {
        throw new Error(result.error || 'Error during loading profile')
    }







    const user = result.user

    label_name.textContent = user.name;

    if (user.nickname) {
        nickname.textContent = '@' + user.nickname;
    }

    else {
        nickname_elements.forEach(label => {
            label.style.display = 'none';
        })
    }


    seconds_balance.textContent = user.seconds_balance;


    if (user.plus_status) {
        plus_status.textContent = 'True';

    } else {
        plus_elements.forEach(label => {
            label.style.display = 'none';
        })

    }
}

loadProfile()