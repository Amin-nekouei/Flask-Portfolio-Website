# Flask Portfolio Website

My personal portfolio site, built with Python and Flask. It has four pages (about, projects, résumé and contact) that share a responsive Bootstrap 5 layout and are rendered with Jinja templates.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap_5-7952B3?logo=bootstrap&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)

## Pages

| Route | Page |
|---|---|
| `/` | About me: background, studies and interests |
| `/projects/` | Project cards with descriptions, dates and technologies |
| `/resume` | Education, skills, academic projects and work experience |
| `/contact` | Contact details |

## How it works

- **Flask routing and Jinja templates.** Each page is a template in `templates/`. A context processor injects the current year into every template for the footer.
- **Data-driven project list.** The projects page is generated in the browser from a JavaScript array in `static/js/portfolio.js`, so adding a project means adding one object, not editing HTML.
- **Responsive layout.** Bootstrap 5's grid and navbar make the site work on phones, tablets and desktops.

## Run it locally

```bash
git clone https://github.com/Amin-nekouei/Flask-Portfolio-Website.git
cd Flask-Portfolio-Website
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Then open http://127.0.0.1:5000.

## Project structure

```
├── main.py                 # Flask app and routes
├── requirements.txt
├── templates/              # index, projects, resume, contact
└── static/
    ├── style.css
    ├── js/portfolio.js     # Project data + rendering
    └── *.png / bg.gif      # Images and project thumbnails
```

## Author

**Amin Nekouei** · [LinkedIn](https://www.linkedin.com/in/amin-nekouei) · [GitHub](https://github.com/Amin-nekouei)
