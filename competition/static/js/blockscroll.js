let blockTimer = null;

function stopBlockScroll() {
    clearTimeout(blockTimer);
    blockTimer = null;
}

function autoScroll() {
    stopBlockScroll();
    const tableContainer = document.getElementById("table-container");
    const scrollStep = tableContainer.clientHeight - 100;
    const pauseDuration = 15000;

    function scroll() {
        if (tableContainer.scrollTop + tableContainer.clientHeight >= tableContainer.scrollHeight - 1) {
            location.reload();
        }

        tableContainer.scrollBy({top: scrollStep, behavior: 'smooth'});
        blockTimer = setTimeout(() => {
            scroll();
        }, pauseDuration);
    }

    blockTimer = setTimeout(() => {
        scroll();
    }, pauseDuration);
}