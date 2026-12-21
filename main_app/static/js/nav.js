const nav = document.querySelector('nav')
let lastScroll = window.scrollY

window.addEventListener('scroll', () => {
    if (window.scrollY > lastScroll && window.scrollY > nav.offsetHeight) {
        nav.classList.add('nav-hidden')
    } else {
        nav.classList.remove('nav-hidden')
    }

    lastScroll = window.scrollY
})
