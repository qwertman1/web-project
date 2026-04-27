document.addEventListener('DOMContentLoaded', () => {
    const steamBtn = document.getElementById('steam-login-btn');
    if (steamBtn) {
        steamBtn.onclick = function() {
            window.location.href = '/login/steam';
        };
    }
});