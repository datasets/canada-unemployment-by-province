#!/bin/sh
# Download Statistics Canada table 14-10-0287-01 (Labour Force Survey, monthly) as a zipped CSV into archive/ (61 MB).
set -eu
mkdir -p "$(dirname "$0")/../archive"
cd "$(dirname "$0")/../archive"
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o lfs.zip \
  https://www150.statcan.gc.ca/n1/tbl/csv/14100287-eng.zip
