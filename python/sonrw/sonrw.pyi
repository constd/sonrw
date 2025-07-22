# ruff: noqa: E501, F401
import pathlib

class AudioFileInfo:
    name: str | pathlib.Path
    frames: int
    samplerate: int
    channels: int
    format: str
    subtype: str
    endian: str
    format_info: str
    subtype_info: str
    sections: int
    extra_info: str
    duration: float
    def __new__(cls, path: str | pathlib.Path): ...
    def __repr__(self) -> str: ...
