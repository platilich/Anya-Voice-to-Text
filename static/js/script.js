let app = window.Telegram?.WebApp; // получаем данные от телеграм


async function loadProfile() {
    app?.ready(); // если внутри то продолжаем работу
    app?.expand(); // доступная высота


    if (!app?.initData) { // проверка на запуск внутри телеграмм
        status.textContent = 'Open page through Telegram'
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

    document.getElementById('name').textContent = user.name;

    if (user.nickname) {
        document.getElementById('nickname').textContent = '@' + user.nickname;
    }

    else {
        document.querySelectorAll('.nickname_label').forEach(label => {
            label.style.display = 'none';
        })
    }


    document.getElementById('seconds_balance').textContent = user.seconds_balance;
    document.getElementById('count_recognise').textContent = user.count_recognise;


    if (user.plus_status) {
        document.getElementById('plus_status').textContent = 'True';

    } else {
        document.querySelectorAll('.plus_label').forEach(label => {
            label.display.style = 'none';
        })

    }


    document.getElementById('registered').textContent = user.created_at;
}

loadProfile()