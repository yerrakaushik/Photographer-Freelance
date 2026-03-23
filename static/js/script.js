/*
 * script.js - Global JavaScript behaviors using jQuery
 *
 * WHY JQUERY?
 * jQuery wraps complex DOM operations into simple, readable methods.
 * $("selector").method() is much shorter than document.querySelector().addEventListener().
 * It's widely used in academic/beginner projects and works well with Bootstrap.
 *
 * $(document).ready() ensures this code runs AFTER the HTML is fully loaded.
 * Without it, JS might run before elements exist in the DOM (causing errors).
 */

$(document).ready(function () {

    // -------------------------------------------------------
    // AUTO-DISMISS FLASH ALERTS after 4 seconds
    // Bootstrap's alert can be dismissed manually (via the X button).
    // We also auto-dismiss it so it doesn't clutter the screen.
    // -------------------------------------------------------
    setTimeout(function () {
        // jQuery .fadeOut() gradually reduces opacity to 0, then hides the element
        $(".alert").fadeOut("slow");
    }, 4000); // 4000 milliseconds = 4 seconds


    // -------------------------------------------------------
    // CONFIRM LOGOUT with a small prompt
    // jQuery .on("click") attaches a click event listener.
    // This intercepts the click on the Logout link before navigation.
    // -------------------------------------------------------
    $("a[href*='logout']").on("click", function (e) {
        // confirm() is a native browser dialog — returns true or false
        if (!confirm("Are you sure you want to logout?")) {
            e.preventDefault(); // Cancel navigation if user clicks "Cancel"
        }
    });


    // -------------------------------------------------------
    // NAVBAR ACTIVE LINK HIGHLIGHTING
    // Compares each nav link's href to the current page URL.
    // If it matches, adds the Bootstrap "active" class.
    // -------------------------------------------------------
    var currentPath = window.location.pathname;
    $(".nav-link").each(function () {
        // this refers to the current DOM element in the each() loop
        if ($(this).attr("href") === currentPath) {
            $(this).addClass("active fw-bold");
        }
    });

});
