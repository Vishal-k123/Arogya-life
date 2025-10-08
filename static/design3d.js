

document.addEventListener('DOMContentLoaded', () => {
    const container = document.querySelector('.container');
    if (container) {
        container.style.transition = 'transform 1s';
        let angle = 0;
        setInterval(() => {
            angle = (angle + 1) % 100;
            container.style.transform = `rotateY(${angle}deg) rotateX(${angle / 2}deg)`;
        }, 30);
    }
});
