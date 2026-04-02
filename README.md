# AI Test Case Generator

## Setup

pip install -r requirements.txt  
playwright install  

## Run Generator

python cli.py --story "User should login with valid credentials"

## Run Tests

pytest  

## Allure Report

allure serve reports/allure-results  

## HTML Report

pytest --html=reports/report.html