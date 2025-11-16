#!/bin/bash
cd /var/www/boston-investment-finder/backend
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart backend
