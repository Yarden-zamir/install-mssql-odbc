#!/usr/bin/env bash
set -euo pipefail

source /etc/os-release
repo=$(mktemp --suffix=.deb)
trap 'rm -f "$repo"' EXIT
curl --fail --show-error --silent --location --retry 3 \
  "https://packages.microsoft.com/config/ubuntu/$VERSION_ID/packages-microsoft-prod.deb" -o "$repo"
sudo dpkg -i "$repo"
sudo apt-get -o Acquire::Retries=3 update
sudo ACCEPT_EULA=Y apt-get -o Acquire::Retries=3 install -y msodbcsql18 mssql-tools18 unixodbc-dev
odbcinst -q -d -n 'ODBC Driver 18 for SQL Server'
