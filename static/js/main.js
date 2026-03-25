// Document ready function
$(document).ready(function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });
    
    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'))
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl)
    });
    
    // Smooth scrolling for anchor links
    $('a[href*="#"]').on('click', function(e) {
        if ($(this).attr('href') !== '#' && $(this).attr('href').startsWith('#')) {
            e.preventDefault();
            var target = $(this).attr('href');
            if ($(target).length) {
                $('html, body').animate({
                    scrollTop: $(target).offset().top - 70
                }, 1000);
            }
        }
    });
    
    // Navbar scroll effect
    $(window).scroll(function() {
        if ($(this).scrollTop() > 50) {
            $('.navbar').addClass('scrolled');
        } else {
            $('.navbar').removeClass('scrolled');
        }
    });
    
    // Gallery filter (if needed)
    $('.filter-btn').on('click', function() {
        var filterValue = $(this).attr('data-filter');
        $('.filter-btn').removeClass('active');
        $(this).addClass('active');
        
        if (filterValue === 'all') {
            $('.gallery-item').show();
        } else {
            $('.gallery-item').hide();
            $('.gallery-item[data-category="' + filterValue + '"]').show();
        }
    });
    
    // Newsletter form submission
    $('#newsletter-form').on('submit', function(e) {
        e.preventDefault();
        var email = $(this).find('input[type="email"]').val();
        
        // Simple validation
        if (email === '') {
            alert('Please enter your email address.');
            return;
        }
        
        // Here you would normally send the data to your server
        // For demonstration, we'll just show a success message
        $('#newsletter-form').html('<div class="alert alert-success">Thank you for subscribing!</div>');
    });
    
    // Contact form validation
    $('#contact-form').on('submit', function(e) {
        var isValid = true;
        $(this).find('input, textarea').each(function() {
            if ($(this).prop('required') && $(this).val() === '') {
                $(this).addClass('is-invalid');
                isValid = false;
            } else {
                $(this).removeClass('is-invalid');
            }
        });
        
        if (!isValid) {
            e.preventDefault();
        }
    });
    
    // Add to calendar functionality
    $('.add-to-calendar').on('click', function(e) {
        e.preventDefault();
        
        // Get event details
        var title = $(this).data('title');
        var startDate = $(this).data('start-date');
        var endDate = $(this).data('end-date');
        var description = $(this).data('description');
        var location = $(this).data('location');
        
        // Create Google Calendar URL
        var googleCalendarUrl = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(title) + '&dates=' + startDate + '/' + endDate + '&details=' + encodeURIComponent(description) + '&location=' + encodeURIComponent(location);
        
        // Open in new window
        window.open(googleCalendarUrl, '_blank');
    });
    
    // Initialize 3D models when modals are opened
    $('.virtual-tour-modal').on('shown.bs.modal', function() {
        var modelViewer = $(this).find('.model-viewer');
        if (modelViewer.length) {
            // Initialize 3D viewer here
            // This would depend on the specific 3D library you're using
        }
    });
    
    // Reset modals when closed
    $('.modal').on('hidden.bs.modal', function() {
        $(this).find('iframe').attr('src', $(this).find('iframe').attr('src'));
    });
});

// Function to initialize 3D model viewer
function init3DViewer(containerId, modelUrl) {
    // This function would initialize your 3D model viewer
    // Implementation depends on the specific library you're using (e.g., Three.js, Babylon.js)
    console.log('Initializing 3D viewer for:', modelUrl);
}