#!/bin/bash
APP_DIR="/var/www/boston-investment-finder/frontend"

cd \$APP_DIR

npm install
npm run build

pm2 delete boston-frontend || true
pm2 start pm2_process.json
pm2 save

echo "Frontend deployed."
