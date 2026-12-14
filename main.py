# server
from fastapi import FastAPI, Request
from fastapi.responses import Response, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi_utils.tasks import repeat_every
from slowapi.errors import RateLimitExceeded
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

import base64
import requests
import json
import os

AUTH_CLIENT_ID = base64.b64decode("ZlgySnhkbW50WldLMGl4VA==").decode()
AUTH_CLIENT_SECRET = base64.b64decode("MU5tNUFmREFqeHJnSkZKYktOV0xlQXlLR1ZHbUlOdVhQUExIVlhBdnhBZz0=").decode()
REQUEST_CLIENT_ID = base64.b64decode("bHczdlI2R0UxdnROQnNqdg==").decode()
REQUEST_CLIENT_SECRET = base64.b64decode("WTh0SXBxS0p4czlCRUl3WXIwSTliU2JNV0Rzb2dYSng5TGFOM21DSHdENCUzRA==").decode()

USER_AGENT = "okhttp/5.3.2"
SCOPE = "r_usr+w_usr+w_sub"

class tidal:
    # for personal tokens: https://openapi.tidal.com/v2/trackManifests/146993406?countryCode=&formats=FLAC&manifestType=MPEG_DASH&uriScheme=DATA&usage=PLAYBACK&adaptive=true

    def refreshTidalToken(tokfile):
        print("[tidal] refreshing token")

        data = {
            "client_id": AUTH_CLIENT_ID,
            "scope": SCOPE,
            "device_code": tokfile["deviceCode"],
            "grant_type": "refresh_token",
            "refresh_token": tokfile["refreshToken"]
        }
        headers = {
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "Accept-Language": "en-US,en;q=0.9",
            "X-Platform": "android",
        }
        
        r = requests.post("https://auth.tidal.com/v1/oauth2/token", data=data, headers=headers)
        r.raise_for_status()
        r = r.json()

        print("[tidal] refreshed token")
        
        access_token = r["access_token"]
        user_id = r["user_id"]
        
        return {
            "accessToken": access_token,
            "userID": user_id,
            "deviceCode": tokfile["deviceCode"],
        }

    def search(query, token, page):
        headers = {
                    "User-Agent": USER_AGENT,
                    "Accept": "application/json",
                    "Accept-Encoding": "gzip",
                    "Accept-Language": "en-US,en;q=0.9",
                    "X-Platform": "android",
                    "Authorization": f"Bearer {token}"
                }
        
        r = requests.get(f"https://api.tidal.com/v1/search/tracks?query={query}&limit=25&offset={(page-1) * 25}&countryCode=US", headers=headers)
        r.raise_for_status()
            
        return r.json()

    def searchAlbum(query, token, page):
        headers = {
                    "User-Agent": USER_AGENT,
                    "Accept": "application/json",
                    "Accept-Encoding": "gzip",
                    "Accept-Language": "en-US,en;q=0.9",
                    "X-Platform": "android",
                    "Authorization": f"Bearer {token}"
                }
        
        r = requests.get(f"https://api.tidal.com/v1/search/albums?query={query}&limit=25&offset={(page-1) * 25}&countryCode=US", headers=headers)
        r.raise_for_status()
        
        return r.json()

    def track(trackID, token):
        headers = {
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
                "Accept-Encoding": "gzip",
                "Accept-Language": "en-US,en;q=0.9",
                "X-Platform": "android",
                "Authorization": f"Bearer {token}"
            }
        r = requests.get(f"https://api.tidal.com/v1/tracks/{trackID}?countryCode=US", headers=headers)
        if r.status_code == 404: return 404
        r.raise_for_status()
        return r.json()

    def album(trackID, token):
        headers = {
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
                "Accept-Encoding": "gzip",
                "Accept-Language": "en-US,en;q=0.9",
                "X-Platform": "android",
                "Authorization": f"Bearer {token}"
            }

        r = requests.get(f"https://api.tidal.com/v1/albums/{trackID}?countryCode=US", headers=headers)
        r.raise_for_status()

        r2 = requests.get(f"https://api.tidal.com/v1/albums/{trackID}/items?countryCode=US&limit=100", headers=headers)
        r2.raise_for_status()

        finalItems = []
        items = r2.json().get('items')
        for item in items:
            finalItems.append(item.get('item'))

        data = r.json()
        data['tracks'] = finalItems

        return data

# main
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(openapi_url=None)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

tidalCred = json.loads(os.environ["LITTLE_TIDAL_API_CRED"])

@app.on_event("startup")
@repeat_every(seconds=60 * 60 * 2)
def refresh():
    global GlobalTidalToken, tidalCred
    GlobalTidalToken = tidal.refreshTidalToken(tidalCred)

@app.get("/search")
@limiter.limit("10/minute")
def search(request: Request, q:str="", st:str='tracks', p:int=1):
    try:
        if p == 0: return Response(json.dumps({"error": f"Invalid page number '{p}'"}), status_code=422, media_type="application/json")

        if st == "tracks":
            results = tidal.search(q, GlobalTidalToken['accessToken'], p)
        elif st == "albums":
            results = tidal.searchAlbum(q, GlobalTidalToken['accessToken'], p)
        else:
            return Response(json.dumps({"error": f"Unknown search type {st}"}), status_code=422, media_type="application/json")

        return results
    except Exception as e:
        return Response(json.dumps({"error": f"{e}"}), status_code=500)

@app.get("/track")
@limiter.limit("10/minute")
def track(request: Request, id:int|None=None):
    try:
        if id is None:
            return {"error": f"Missing ID"}
        
        track = tidal.track(id, token=GlobalTidalToken["accessToken"])

        if track == 404:
            return Response(json.dumps({"error": f"Album with ID {id} does not exist."}), status_code=404, media_type="application/json")

        return track
    except Exception as e:
        return Response(json.dumps({"error": f"{e}"}), status_code=500, media_type="application/json")

@app.get("/album")
@limiter.limit("10/minute")
def album(request: Request, id:int|None=None):
    try:
        if id is None:
            return {"error": f"Missing ID"}
        
        track = tidal.album(id, token=GlobalTidalToken["accessToken"])

        if track == 404:
            return Response(json.dumps({"error": f"Album with ID {id} does not exist."}), status_code=404, media_type="application/json")

        return track
    except Exception as e:
        return Response(json.dumps({"error": f"{e}"}), status_code=500, media_type="application/json")

@app.get("/")
def home(request: Request):
    return HTMLResponse("""
basically a remake of binimim's hifi-API (response-wise) except it's only got /search, /track and /album + there's less params lol<br>
/search accepts 'q' (query string), 'st' (search type: tracks, albums) and 'p' (page number, 25 per page)<br>
/track and /album just take 'id' (a TIDAL track/album ID)<br>
it's only different in one way: albums have tracklists built in, and they're just in a 'tracks' array, not TIDAL's <b>awful</b> album tracklist format<br>
i've not rate limited it that badly (~10 req per min per endpoint) and Access-Control-Allow-Origin is set to *<br><br>
just be nice
""")