let home_block = document.getElementById('profile_block');
let shop_block = document.getElementById('shop_block');
let settings_block = document.getElementById('settings_block');


let btn_profile = document.getElementById('btn_profile');
let btn_shop = document.getElementById('btn_shop');
let btn_settings = document.getElementById('btn_settings');


let windows = document.querySelectorAll('.content_block')
let tabs = document.querySelectorAll('.tab');



function CleanStatusTabs() {
    tabs.forEach(
        btn => btn.classList.remove('active')
    )

    windows.forEach(
        window => window.classList.remove('block')
    )
}




btn_profile.addEventListener('click', function() {
    home_block.style.display = 'block';
    shop_block.style.display = 'none';
    settings_block.style.display = 'none';

    CleanStatusTabs();
    btn_profile.classList.add('active');



})



btn_shop.addEventListener('click', function() {
    home_block.style.display = 'none';
    shop_block.style.display = 'block';
    settings_block.style.display = 'none';

    CleanStatusTabs();
    btn_shop.classList.add('active');
})



btn_settings.addEventListener('click', function() {
    home_block.style.display = 'none';
    shop_block.style.display = 'none';
    settings_block.style.display = 'block'

    CleanStatusTabs();
    btn_settings.classList.add('active');
})



document.addEventListener('DOMContentLoaded', function() {
    home_block.style.display = 'block';
    shop_block.style.display = 'none';
    settings_block.style.display = 'none';
})