let app = window.Telegram?.WebApp; // получаем данные от телеграм
let status = document.getElementById('status') // метка статус
let profile = document.querySelector('#profile') // метка profile



async function loadProfile() {
    app?.ready(); // если внутри то продолжаем работу
    app?.expand(); // доступная высота


    if (!app?.initData) { // проверка на запуск внутри телеграмм
        status.textContent = 'Open page through Telegram'
        return;
    }

    try {
        const response = await fetch('/api/me', {
            headers: {
                'X-Telegram-Init-Data': app.initData
            }
        })

        const result = await response.json()

        if (!response.ok) {
            throw new Error(result.error || 'Error during loading profile')
        }

        const user = result.user

        document.getElementById('name').textContent = user.name
        document.getElementById('nickname').textContent = user.nickname
        document.getElementById('seconds_balance').textContent = user.seconds_balance
        document.getElementById('recognitions').textContent = user.recognitions
        document.getElementById('registered').textContent = user.registated




    } catch (error) {
        status.textContent = error.message
    }



}

loadProfile()