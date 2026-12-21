from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from player import IPodPlayer, Song

app = FastAPI(title="RetroPod API")


pod = IPodPlayer()
pod.add_song(Song("s1", "Blinding Lights", "The Weeknd", 200))
pod.add_song(Song("s2", "Levitating", "Dua Lipa", 203))
pod.add_song(Song("s3", "Starboy", "The Weeknd", 230))


# --- Pydantic Validation Schemas ---

class VolumeChange(BaseModel):
    delta: int


class NewSong(BaseModel):
    song_id: str
    title: str
    artist: str
    duration_sec: int = Field(gt=0) 


# --- Helper Functions (Serialization) ---

def serialize_song(song):
    if song is None:
        return None
    return {
        "song_id": song.song_id,
        "title": song.title,
        "artist": song.artist,
        "duration_sec": song.duration_sec,
    }


def get_player_state():
    return {
        "current_song": serialize_song(pod.get_current_song()),
        "is_playing": pod.is_playing,
        "volume": pod.get_volume(),
    }


# --- API Endpoints ---

@app.get("/player/state")
def read_state():
    return get_player_state()


@app.get("/playlist")
@app.get("/playlist")
def read_playlist():
    result = []
    for song in pod.playlist:
        result.append(serialize_song(song))
    return result


@app.post("/player/toggle")
def toggle_playback():
    pod.toggle_play()
    return get_player_state()


@app.post("/player/next")
def next_song():
    song = pod.next_track()
    if song is None:
        raise HTTPException(status_code=404, detail="Playlist is empty")
    return get_player_state()


@app.post("/player/prev")
def prev_song():
    song = pod.prev_track()
    if song is None:
        raise HTTPException(status_code=404, detail="Playlist is empty")
    return get_player_state()


@app.post("/player/select/{song_id}")
def select_song(song_id: str):
    song = pod.select_song(song_id)
    if song is None:
        raise HTTPException(status_code=404, detail=f"Song '{song_id}' not found")
    return get_player_state()


@app.patch("/player/volume")
def update_volume(change: VolumeChange):
    pod.change_volume(change.delta)
    return get_player_state()


@app.post("/playlist", status_code=201)
def add_song(new_song: NewSong):
    if new_song.song_id in pod.song_lookup:
        raise HTTPException(status_code=400, detail="Song ID already exists")

    song = Song(
        new_song.song_id,
        new_song.title,
        new_song.artist,
        new_song.duration_sec,
    )
    pod.add_song(song)
    return serialize_song(song)