document.addEventListener('DOMContentLoaded', function() {
    const icon = document.querySelector('uk-icon[icon="calendar"]');
    const input = document.getElementById('j_datetime');
    if (icon && input) {
        icon.style.cursor = 'pointer';
        icon.addEventListener('click', () => input.showPicker());
    }

    const links = document.querySelectorAll('a');
    links.forEach(link => {
        link.style.cursor = 'pointer';
    });
});

