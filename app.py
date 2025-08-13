# flask logic

import os

from flask import Flask, render_template, request
import requests

app = Flask(__name__)
API_KEY = os.getenv("your_api_key")

@app.route('/', methods=['GET', 'POST'])
def index():
    # same as before
    ...

# Important: don't run app here
