"""
This module contains the service functions for Google Authentication.
It provides functions to set up the Google OAuth client and to extract user information from the Google token.

params: google - Generated from the google_setup function in googleService.py

Author: Okesh
Version: 1.0
Date: May 2026
"""

def userinfo_from_google(google):
    token = google.authorize_access_token()
    user_info = token.get("userinfo")
    return user_info


# Use in auth route to extract user info from google token
# Eg.
# -----------------------
# user_info = userinfo_from_google(google)

# session['user'] = {
#     "name": user_info.get("name")
#     "email": user_info.get("email")
#     "picture": user_info.get("picture")
# }
# -----------------------
