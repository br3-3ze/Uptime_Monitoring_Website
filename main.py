"""
This main file will change im just trying to figure things
out to making a good uptime monitoring system
"""
import requests
from flask import Flask, render_template, redirect, request
from flask_scss import Scss

def create_app():
    """
    This function creates a flask application, routes webpages,
    and renders their html templates to the right route. 
    """
    app= Flask(__name__)
    Scss(app)

    @app.route('/', methods=["POST", "GET"])
    def home():
        if request.method== "POST":
            button_pressed= request.form.get("checkWeb")

            if button_pressed== "checkButton":
                website_url= request.form.get("websiteUrl")
                return render_template("index.html", website=website_url)

        return render_template("index.html")
    return app


def google_status():
    """
    This is a function that checks the status of google.
    It uses request to find the status code of google,
    and prints out whether google is currently running
    """
    url= requests.get("https://google.com", timeout=5)

    if str(url) == "<Response [200]>":
        print("Google is currently running")
    else:
        print("Google is not currently running")


def main():
    """
    Main calls the create_app function and then runs,
    that same created application. 
    """
    app= create_app()
    app.run(debug= True)


main()
