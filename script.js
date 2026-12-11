
const themeToggle = document.getElementById("theme-toggle");
const heroVideo = document.getElementById("hero-video");

themeToggle.addEventListener("click", () => {

    const currentTheme = document.body.dataset.theme;

    if (currentTheme === "light") {
        document.body.dataset.theme = "dark";
        themeToggle.textContent = "Light Mode";
        heroVideo.src = "/dark_theme_hero.mp4";
    } 
    else {
        document.body.dataset.theme = "light";
        themeToggle.textContent = "Dark Mode";
        heroVideo.src = "/light_theme_hero.mp4";
    }

    heroVideo.load();
    heroVideo.play();

});