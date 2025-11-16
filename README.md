# Boston Investment Finder

A full-stack real estate investment analysis platform using **Next.js**, **FastAPI**, and **PostgreSQL**, deployed on **AWS EC2 + RDS**.

## Features
- Redfin property ingestion (free JSON endpoint)
- Zillow rent estimates
- WalkScore, Census, Crime API integration
- 55 investment filters
- Investment scoring engine
- Google Login (OAuth2)
- Saved searches
- Map search (Leaflet + OpenStreetMap)
- EC2 deployment scripts
- Nginx reverse proxy
- PM2 and Gunicorn process management
- PostgreSQL on RDS

## Tech Stack
### Frontend
- Next.js 14 (App Router)
- React
- Leaflet map
- Google OAuth (placeholder)

### Backend
- FastAPI
- Gunicorn + Uvicorn workers
- PostgreSQL (SQLAlchemy)
- AWS EC2 deployment optimized

### Infrastructure
- EC2 (Ubuntu 22.04 LTS)
- RDS PostgreSQL
- Nginx
- PM2
- Certbot (optional when domain available)

## Deployment
Full EC2 deployment instructions are in:
infra/aws/README_AWS_EC2.md

bash
Copy code

## Maintainer
Hitesh — hht179@gmail.com

