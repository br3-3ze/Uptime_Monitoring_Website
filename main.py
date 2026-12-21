"""
This main file will change im just trying to figure things
out to making a good uptime monitoring system
"""
import requests


def main():
    """
    This is the main function
    """
    url= requests.get("https://google.com", timeout=5)
    if str(url) == "<Response [200]>":
        print("Google is currently running")
    else:
        print("Google is not currently running")


main()
