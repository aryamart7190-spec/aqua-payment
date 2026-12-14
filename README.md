# Makhdoom Ashraf Jahangir Simnani – Django Website

Responsive Hindi-first Django website based on the two supplied design references. Includes public home page, menu-managed content pages, event calendar, digital PDF library, gallery, YouTube live embed, contact form and Django admin.

## Local setup
Python 3.11/3.12 recommended.
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and admin at /admin/.

## Add pages in Admin
Create pages with these suggested slugs because home shortcuts link to them:
- hayat — हयाते मुबारक
- ziyarat-guide — जियारत गाइड
- talimat-dua-amal — तालीमात, दुआ एवं अमल
- travel-stay-food — यात्रा, ठहरना एवं भोजन
- silsila-ashrafiya — सिलसिला-ए-अशरफिया
Set menu visibility and ordering in the Page admin.

## Features managed in Admin
- Pages: content, summary, image and navigation order.
- Events: publish confirmed dates and descriptions.
- Media items: upload rights-cleared photo/audio/video or link YouTube.
- Library books: upload PDF and optional cover.
- Contact messages: review visitor enquiries.

Religious calendar dates are intentionally entered by an admin after confirmation; the project does not guess or calculate Hijri/Nauchandi dates.

## Live video
Set `YOUTUBE_LIVE_URL` in `.env` to a YouTube embed URL, e.g. `https://www.youtube.com/embed/VIDEO_ID`.

## PostgreSQL deployment
Set environment variables on the hosting provider:
```env
DEBUG=False
SECRET_KEY=long-random-secret
ALLOWED_HOSTS=your-domain.example
CSRF_TRUSTED_ORIGINS=https://your-domain.example
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DBNAME
SITE_NAME=Kichhaochha Ziyarat Guide
```
Then run `python manage.py migrate` and `python manage.py collectstatic --noinput`. A Procfile for Gunicorn is included. Configure persistent media/object storage and automated backups before production.

## GitHub
```bash
git init
git add .
git commit -m "Initial Django website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Never commit `.env`, credentials, private records or database backups.

## Important before public launch
This is an independent informational portal, not an official Dargha website. Keep the disclaimer accurate. Donation/payment is disabled by default; do not enable collection until entity/beneficiary, authority, bank account, tax, payment provider, receipts, privacy and applicable legal requirements have been reviewed by qualified professionals. Upload only content you have permission to publish. Add CAPTCHA/rate limiting, email delivery, monitoring and backups for production.

Not included: online payment, user/donor accounts, automated religious calendar, AI assistant, WhatsApp integration and mobile apps. These require separate design, credentials, compliance review and testing.
