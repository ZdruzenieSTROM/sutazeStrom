let smoothFrame = null;
let smoothTimer = null;

function stopSmoothScroll() {
    clearTimeout(smoothTimer);
    cancelAnimationFrame(smoothFrame);
    smoothTimer = null;
    smoothFrame = null;
}

function smoothScroll() {
    stopSmoothScroll();
    const tableContainer = document.getElementById("table-container");
    const speed = 1;
    const startDelay = 4000;
    const endDelay = 4000;

    function scroll() {
        if (tableContainer.scrollTop + tableContainer.clientHeight >= tableContainer.scrollHeight - 1) {
            smoothTimer = setTimeout(() => {
                location.reload();
            }, endDelay);
            return;
        }

        tableContainer.scrollTop += speed;
        smoothFrame = requestAnimationFrame(scroll);
    }

    smoothTimer = setTimeout(() => {
        smoothFrame = requestAnimationFrame(scroll);
    }, startDelay);
}