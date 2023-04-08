# Finance Legacy Data Access

## Getting started
1. Make sure Python 3.9.10 is installed.
2. Clone this repo.
3. Create python virtual environment and install requiments.
4. Create .env file with server information.
5. Create app_config.py with msal information.
6. Serve locally with "flask run" in terminal.


## Setup on the server
Server URL : finlegacydb1.cdu.edu.au
Login : setup your login with Corey Hoffman
Project file directory : /opt/finance-legacy-data-access

Create virtual environment: python -m venv .venv
Activate environment: source .venv/bin/activate
Install requirements: pip install -r requirements.txt

follow this guide: https://www.rosehosting.com/blog/how-to-deploy-flask-application-with-nginx-and-gunicorn-on-ubuntu-20-04/

## Create a Systemd Service File
sudo nano /etc/systemd/system/flask.service

[Unit]
Description=Gunicorn instance to serve Finance legacy data access app
After=network.target
[Service]
User=finance
Group=finance
WorkingDirectory=/opt/finance-legacy-data-access/
Environment="PATH=/opt/finance-legacy-data-access/.venv/bin"
ExecStart=/opt/finance-legacy-data-access/.venv/bin/gunicorn --bind 0.0.0.0:5123 wsgi:app
[Install]
WantedBy=multi-user.target

## Configure Nginx as a Reverse Proxy
sudo nano /etc/nginx/conf.d/finance.conf

server {
    listen 80;
    server_name finlegacydb1.cdu.edu.au;
    location / {
        <!-- include proxy_params; -->
        proxy_pass  http://127.0.0.1:5123;
    }
}

## debug server log
sudo tail -f /var/log/nginx/error.log

## debug python
sudo journalctl -u finance -f

## network traffic
sudo tcpdump -ni lo port 5123 -s0 -A