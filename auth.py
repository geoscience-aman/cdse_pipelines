from oauthlib.oauth2 import BackendApplicationClient
from requests_oauthlib import OAuth2Session
import os
from dotenv import load_dotenv

def get_session(env_file=".env.cop"):
    load_dotenv(env_file)
    client_id = os.getenv("SH_CLIENT_ID")
    client_secret = os.getenv("SH_CLIENT_SECRET")

    client = BackendApplicationClient(client_id=client_id)
    session = OAuth2Session(client=client)

    token = session.fetch_token(
        token_url="https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token",
        client_secret=client_secret,
        include_client_id=True
    )

    return session