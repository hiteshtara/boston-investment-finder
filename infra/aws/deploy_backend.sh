#!/bin/bash
APP_DIR="/var/www/boston-investment-finder/backend"

cd \$APP_DIR
source venv/bin/activate

pip install -r requirements.txt

sudo systemctl restart backend

echo "Backend deployed."
