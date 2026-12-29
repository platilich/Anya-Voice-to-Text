const tg = window.Telegram?.WebApp;
const haptic = tg?.HapticFeedback;

let codes = document.querySelectorAll('code')
let tabes = document.querySelectorAll('.tab')


codes.forEach(function(code) {
    code.addEventListener('click', function() {
        navigator.clipboard.writeText(this.textContent);
        haptic?.impactOccurred("medium");

    })

})



tabes.forEach(function(tab) {
    tab.addEventListener('click', function() {
        haptic?.impactOccurred("medium");

    })
})