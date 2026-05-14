"""
Google OAuth setup and configuration for Flask application.

This module initializes the OAuth2.0 client for Google authentication and provides
a function to set up the Google OAuth client with the necessary credentials and configuration.

Author: Okesh
Version: 1.0
Date: May 2026
"""

from authlib.integrations.flask_client import OAuth
from main import initialize_app

app = initialize_app()
oauth = OAuth(app)

# What initialize_app() should look like in main.py
# ----------------
# def initialize_app():
#     app = Flask(__name__)
#     CORS(app, supports_credentials=True)

#     return app
# ----------------


# What create_app() should look like in main.py
# ----------------
# def create_app(app):
#     from routes.auth import auth_bp
#     from routes.health import health_bp
#     app.register_blueprint(auth_bp)
#     app.register_blueprint(health_bp) ........... ........ .....
#   return app
# ----------------


# Pass the app instance to the create_app(app) function in main.py
# and call the function in the if __name__ == "__main__" block after initializing the app instance eg.
# -----------------
# if __name__ == "__main__":
#     init_app = initialize_app()
#     app = create_app(init_app)
#     app.run(debug=True, use_reloader=True)
# -----------------

def google_setup(_GOOGLE_CLIENT_ID, _GOOGLE_CLIENT_SECRET):
    google = oauth.register(
        name='google',
        client_id=_GOOGLE_CLIENT_ID,
        client_secret=_GOOGLE_CLIENT_SECRET,
        server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
        client_kwargs={
            'scope': 'openid email profile'
        }
    )

    return google


# Call google_setup in auth route immediately after declaring the Blueprint 
# and pass the client id and secret from environment variables eg.
# --------------------------
# import os
# auth_bp = Blueprint('auth_bp', __name__, url_prefix='/api/v1/auth')

# GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
# GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

# google = google_setup(GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET)
# --------------------------
