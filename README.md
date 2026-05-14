## Google OAuth2.0 Functions & Files


**1. googleService.py**


Contains functions to setup google oauth client


a. `google_setup(_GOOGLE_CLIENT_ID, _GOOGLE_CLIENT_SECRET)`


Parameters:


`_GOOGLE_CLIENT_ID`: User google client id gotten from .env file


`_GOOGLE_CLIENT_SECRET`: User google client secret gotten from .env file

Returning:


`google`: The object instance to interact with the oauth's internal functions


**2. userService.py**


Contains functions to interact with google's oauth internal functions for the client

a. `userinfo_from_google(google)`


Parameters: 


`google`: Object instance created from `googleService.py`


Returning: 


`user_info`: The user's object data returned from google's authentication via oauth.
           May contain (name, email, picture)


### Requirements

Open the `requirements.txt` file and copy all the libraries there and paste it into the `requirememts.txt` file of your project


## Authors


*Name: Okesh*

*Version: 1.0.0*

*Portfolio: Backend Developer*

*Link: [Github](https://github.com/Okesh101)*

*Link: [Portfolio](https://okesh101.github.io/My-Portfolio)*
