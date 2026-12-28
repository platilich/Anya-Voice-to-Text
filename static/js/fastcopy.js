const tg = window.Telegram?.WebApp;
const haptic = tg?.HapticFeedback;

let codes = document.querySelectorAll('code')



codes.forEach(function(code) {
    code.addEventListener('click', function() {
        navigator.clipboard.writeText(this.textContent);
        haptic?.impactOccurred("medium");

    })

})