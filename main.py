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
                website_operability, name= website_status(website_url)

                if str(website_operability)== "<Response [200]>":
                    status= "True"
                else:
                    status= "False"

                return render_template(
                    "index.html",
                    website=website_operability,
                    name= name,
                    status= status,
                )

        return render_template("index.html")
    return app


def website_status(website):
    """
    This is a function that checks the status of website
    It uses request to find the status code of website,
    and returns the websites operability
    """
    https= "https://"
    http= "http://"
    original_website= website

    if website.startswith((https, http)) is False:
        website= "https://"+website

    try:
        url= requests.get(str(website), timeout=5)
        url.raise_for_status()
        return url, original_website     #Have to change later for more sophistication
    except requests.exceptions.ConnectionError:
        return "Could not connect: The website does not exist or DNS failed.", original_website
    except requests.exceptions.Timeout:
        return "The request timed out.", original_website
    except requests.exceptions.HTTPError as e:
        return f"HTTP error occurred: {e}", original_website
    except requests.exceptions.RequestException as e:
        return f"An unexpected error occurred: {e}", original_website


def main():
    """
    Main calls the create_app function and then runs,
    that same created application. 
    """

    app= create_app()
    app.run(debug= True)


main()
