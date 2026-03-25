
$(document).ready(function () {
    setTimeout(function () {
        $(".alert").fadeOut("slow");
    }, 4000);
    $("a[href*='logout']").on("click", function (e) {
        if (!confirm("Are you sure you want to logout?")) {
            e.preventDefault();
        }
    });
    var currentPath = window.location.pathname;
    $(".nav-link").each(function () {
        if ($(this).attr("href") === currentPath) {
            $(this).addClass("active fw-bold");
        }
    });

});
