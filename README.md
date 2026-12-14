# Devonicx Website

Static marketing website for [Devonicx](https://devonicx.com). Plain HTML, CSS and JavaScript with no build step, ready for Vercel.

## Structure
- `*.html` – pages (Home, Services, 9 service pages, About, How We Work, Partner With Us, Engagement Models, Life at Devonicx, Blog, Contact, Privacy Policy, 404)
- `assets/css/style.css` – all styles (brand colours: mint `#1ED992`, navy `#25426C`)
- `assets/js/main.js` – menu, animations, counters, testimonial slider, contact form
- `assets/img/` – logo, white logo, favicon
- `vercel.json` – clean URLs (`/about-us` instead of `/about-us.html`)
- `tools/build.py` – optional generator: edit the content in `tools/*.py` and run `python3 tools/build.py` to regenerate every page

## Deploy on Vercel
Import this repository at vercel.com/new, choose Framework Preset **Other**, leave the build command empty, and deploy.

## Local preview
`npx serve .` then open http://localhost:3000
