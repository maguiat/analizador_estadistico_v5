
function toggleTheme(){
    const h = document.documentElement;
    const c = h.getAttribute('data-bs-theme');
    const n = c === 'light' ? 'dark' : 'light';
    h.setAttribute('data-bs-theme', n);
    localStorage.setItem('theme', n);
}
(() => {
    document.documentElement.setAttribute('data-bs-theme', localStorage.getItem('theme') || 'light');
})();
