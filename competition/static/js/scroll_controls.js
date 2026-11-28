function initScrollControls() {
    var key = 'resultsScrollMode:' + window.location.pathname;
    var btnBlock = document.getElementById('btn-block-scroll');
    var btnSmooth = document.getElementById('btn-smooth-scroll');

    function getMode() {
        return sessionStorage.getItem(key) || 'unset';
    }

    function setButtonState(btn, active) {
        if (!btn) return;
        btn.classList.toggle('active', active);
        btn.setAttribute('aria-pressed', String(active));
    }

    function applyMode(mode) {
        sessionStorage.setItem(key, mode);
        if (typeof stopBlockScroll === 'function') stopBlockScroll();
        if (typeof stopSmoothScroll === 'function') stopSmoothScroll();

        setButtonState(btnBlock, mode === 'block');
        setButtonState(btnSmooth, mode === 'smooth');

        if (mode === 'block' && typeof autoScroll === 'function') {
            autoScroll();
        }
        if (mode === 'smooth' && typeof smoothScroll === 'function') {
            smoothScroll();
        }
    }

    function toggle(mode) {
        applyMode(getMode() === mode ? 'off' : mode);
    }

    if (btnBlock) {
        btnBlock.addEventListener('click', function () {
            toggle('block');
        });
    }
    if (btnSmooth) {
        btnSmooth.addEventListener('click', function () {
            toggle('smooth');
        });
    }

    var initial = getMode();
    applyMode(initial === 'unset' ? 'block' : initial);
}