# little-tidal-api
A tiny API for TIDAL (probably full of vulnerabilities lol), but open for public use on the open internet.

## Endpoints

### `/search`
- `q` (str) - search query
- `st` (str) - search type (`tracks` or `albums`)

Example Response (truncated):
```
{
    "limit": 25,
    "offset": 0,
    "totalNumberOfItems": 229,
    "items": [
        {
            "id": 146993406,
            "title": "Juliet",
            "duration": 279,
            "replayGain": -8.25,
            "peak": 0.988495,
            "allowStreaming": true,
            "streamReady": true,
            "payToStream": false,
            "adSupportedStreamReady": true,
            "djReady": true,
            "stemReady": false,
            "streamStartDate": "2019-04-12T00:00:00.000+0000",
            "premiumStreamingOnly": false,
            "trackNumber": 1,
            "volumeNumber": 1,
            "version": null,
            "popularity": 78,
            "copyright": "Oat Milk Industries and Many Hats Endeavors",
            "bpm": 132,
            "key": "Bb",
            "keyScale": "MINOR",
            "url": "http://www.tidal.com/track/146993406",
            "isrc": "USHM91882113",
            "editable": false,
            "explicit": true,
            "audioQuality": "LOSSLESS",
            "audioModes": [
                "STEREO"
            ],
            "mediaMetadata": {
                "tags": [
                    "LOSSLESS"
                ]
            },
            "upload": false,
            "accessType": null,
            "spotlighted": false,
            "ai": false,
            "artist": {
                "id": 8868940,
                "name": "Cavetown",
                "handle": null,
                "type": "MAIN",
                "picture": "f17504b1-7d99-4988-be93-860804548c92"
            },
            "artists": [
                {
                    "id": 8868940,
                    "name": "Cavetown",
                    "handle": null,
                    "type": "MAIN",
                    "picture": "f17504b1-7d99-4988-be93-860804548c92"
                }
            ],
            "album": {
                "id": 146993405,
                "title": "Animal Kingdom",
                "cover": "f3afc563-17c9-466b-b510-d6e72a9928d6",
                "vibrantColor": "#d0d2a0",
                "videoCover": null
            },
            "mixes": {
                "TRACK_MIX": "0017146ae167e1beb33d54ee024ad9"
            }
        },
...
```

### `/track`
- `id` (int) - TIDAL track ID

Example Response:
```
{
    "id": 146993406,
    "title": "Juliet",
    "duration": 279,
    "replayGain": -8.25,
    "peak": 0.988495,
    "allowStreaming": true,
    "streamReady": true,
    "payToStream": false,
    "adSupportedStreamReady": true,
    "djReady": true,
    "stemReady": false,
    "streamStartDate": "2019-04-12T00:00:00.000+0000",
    "premiumStreamingOnly": false,
    "trackNumber": 1,
    "volumeNumber": 1,
    "version": null,
    "popularity": 74,
    "copyright": "Oat Milk Industries and Many Hats Endeavors",
    "bpm": 132,
    "key": "Bb",
    "keyScale": "MINOR",
    "url": "http://www.tidal.com/track/146993406",
    "isrc": "USHM91882113",
    "editable": false,
    "explicit": true,
    "audioQuality": "LOSSLESS",
    "audioModes": [
        "STEREO"
    ],
    "mediaMetadata": {
        "tags": [
            "LOSSLESS"
        ]
    },
    "upload": false,
    "accessType": "PUBLIC",
    "spotlighted": false,
    "ai": false,
    "artist": {
        "id": 8868940,
        "name": "Cavetown",
        "handle": null,
        "type": "MAIN",
        "picture": "f17504b1-7d99-4988-be93-860804548c92"
    },
    "artists": [
        {
            "id": 8868940,
            "name": "Cavetown",
            "handle": null,
            "type": "MAIN",
            "picture": "f17504b1-7d99-4988-be93-860804548c92"
        }
    ],
    "album": {
        "id": 146993405,
        "title": "Animal Kingdom",
        "cover": "f3afc563-17c9-466b-b510-d6e72a9928d6",
        "vibrantColor": "#d0d2a0",
        "videoCover": null
    },
    "mixes": {
        "TRACK_MIX": "0017146ae167e1beb33d54ee024ad9"
    }
}
```

### `/album`
- `id` (int) - TIDAL album ID

Example Response (truncated):
```
{
    "id": 146993405,
    "title": "Animal Kingdom",
    "duration": 2343,
    "streamReady": true,
    "payToStream": false,
    "adSupportedStreamReady": true,
    "djReady": true,
    "stemReady": false,
    "streamStartDate": "2019-04-12T00:00:00.000+0000",
    "allowStreaming": true,
    "premiumStreamingOnly": false,
    "numberOfTracks": 10,
    "numberOfVideos": 0,
    "numberOfVolumes": 1,
    "releaseDate": "2019-04-12",
    "copyright": "Oat Milk Industries and Many Hats Endeavors",
    "type": "ALBUM",
    "version": null,
    "url": "http://www.tidal.com/album/146993405",
    "cover": "f3afc563-17c9-466b-b510-d6e72a9928d6",
    "vibrantColor": "#d0d2a0",
    "videoCover": null,
    "explicit": true,
    "upc": "193428888548",
    "popularity": 68,
    "audioQuality": "LOSSLESS",
    "audioModes": [
        "STEREO"
    ],
    "mediaMetadata": {
        "tags": [
            "LOSSLESS",
            "HIRES_LOSSLESS"
        ]
    },
    "upload": false,
    "ai": false,
    "artist": {
        "id": 8868940,
        "name": "Cavetown",
        "handle": null,
        "type": "MAIN",
        "picture": "f17504b1-7d99-4988-be93-860804548c92"
    },
    "artists": [
        {
            "id": 8868940,
            "name": "Cavetown",
            "handle": null,
            "type": "MAIN",
            "picture": "f17504b1-7d99-4988-be93-860804548c92"
        }
    ],
    "tracks": [
        {
            "id": 146993406,
            "title": "Juliet",
            "duration": 279,
            "replayGain": -8.25,
            "peak": 0.988495,
            "allowStreaming": true,
            "streamReady": true,
            "payToStream": false,
            "adSupportedStreamReady": true,
            "djReady": true,
            "stemReady": false,
            "streamStartDate": "2019-04-12T00:00:00.000+0000",
            "premiumStreamingOnly": false,
            "trackNumber": 1,
            "volumeNumber": 1,
            "version": null,
            "popularity": 74,
            "copyright": "Oat Milk Industries and Many Hats Endeavors",
            "bpm": 132,
            "key": "Bb",
            "keyScale": "MINOR",
            "url": "http://www.tidal.com/track/146993406",
            "isrc": "USHM91882113",
            "editable": false,
            "explicit": true,
            "audioQuality": "LOSSLESS",
            "audioModes": [
                "STEREO"
            ],
            "mediaMetadata": {
                "tags": [
                    "LOSSLESS"
                ]
            },
            "upload": false,
            "accessType": "PUBLIC",
            "spotlighted": false,
            "ai": false,
            "artist": {
                "id": 8868940,
                "name": "Cavetown",
                "handle": null,
                "type": "MAIN",
                "picture": "f17504b1-7d99-4988-be93-860804548c92"
            },
            "artists": [
                {
                    "id": 8868940,
                    "name": "Cavetown",
                    "handle": null,
                    "type": "MAIN",
                    "picture": "f17504b1-7d99-4988-be93-860804548c92"
                }
            ],
            "album": {
                "id": 146993405,
                "title": "Animal Kingdom",
                "cover": "f3afc563-17c9-466b-b510-d6e72a9928d6",
                "vibrantColor": "#d0d2a0",
                "videoCover": null
            },
            "mixes": {
                "TRACK_MIX": "0017146ae167e1beb33d54ee024ad9"
            }
        },
...
```

## How to Host
1. put this repo's files literally anywhere
2. make a `tidal-tok.json` file in your desired cwd
3. fill it like this (all are strings, so must be enclosed with quotes, except userID):
```
{
    "refreshToken": "YOUR_TIDAL_REFRESH_TOKEN",
    "userID": YOUR_TIDAL_USER_ID,
    "deviceCode": "YOUR_TIDAL_DEVICE_CODE"
}
```
4. run `fastapi run` (careful, if you're configured badly, this could be the open internet)

WE DO NOT SUPPORT VERCEL. WE CANNOT GET THIS TO WORK ON VERCEL.
IF YOU WANT TO TRY (do not), FORK THE REPOSITORY **PRIVATELY** AND UPLOAD YOUR TOKENS THERE. THE SERVER WILL NOT WORK WITHOUT THEM. DO NOT PUSH YOUR TOKENS UPSTREAM.
PLEASE FOR THE LOVE OF GOD JUST RUN IT LOCALLY WITH CLOUDFLARE TUNNEL.

(environment variables are not yet supported, coming soon™︎)

## Disclaimer
This project and it's maintainers are not affiliated with TIDAL in any way. This project does not provide access to audio streams or access to copyrighted materials (and never will). Everything here comes from public APIs.
