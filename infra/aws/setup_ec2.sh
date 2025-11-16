#!/bin/bash
set -e

echo "Updating system..."
sudo apt update && sudo apt upgrade -y

echo "Installing Node.js..."
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

echo "Installing Python..."
sudo apt install -y python3 python3-pip python3-venv

echo "Installing Nginx..."
sudo apt install -y nginx

echo "Installing PM2..."
sudo npm install -g pm2

echo "Installing Git..."
sudo apt install -y git

echo "Setting firewall..."
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable

echo "EC2 setup complete."
