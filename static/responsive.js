document.addEventListener('DOMContentLoaded', () => {
    function adjustLayout() {
        const width = window.innerWidth;
        const formContainer = document.querySelector('.form-container');
        const heading = document.querySelector('h1');

        if (!formContainer || !heading) return;

        if (width <= 480) {
            // Mobile adjustments
            heading.style.fontSize = '1.2rem';
            formContainer.style.padding = '15px 10px';
        } else if (width <= 768) {
            // Tablet adjustments
            heading.style.fontSize = '1.5rem';
            formContainer.style.padding = '20px 15px';
        } else {
            // Desktop adjustments
            heading.style.fontSize = '1.8rem';
            formContainer.style.padding = '30px 25px';
        }
    }

    // Initial adjustment
    adjustLayout();

    // Adjust on window resize
    window.addEventListener('resize', adjustLayout);
});
