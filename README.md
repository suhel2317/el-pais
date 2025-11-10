# 📰 El País Opinion Scraper

This project demonstrates **web scraping**, **API integration**, and **cross-browser testing** using Selenium.

---

## 🚀 Features
- Scrapes 5 latest opinion articles from [El País](https://elpais.com/).
- Extracts **title**, **content**, and **cover image**.
- Translates titles (Spanish → English).
- Finds words repeated **more than twice** in translated titles.
- Validates functionality across browsers with **BrowserStack**.

---

## 🧠 Setup

```bash
git clone <your_repo_url>
cd opinion_scraper
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate
pip install -r requirements.txt
