"""
Shared test fixtures and configuration for sonrw tests.

This module provides common fixtures and test utilities used across
multiple test modules, particularly for audiofileinfo testing.
"""

import math
import struct
import tempfile
import wave
from collections.abc import Generator
from pathlib import Path
from typing import Any

import pytest


@pytest.fixture
def temp_directory() -> Generator[Path, None, None]:
    """
    Provide a temporary directory for test files.

    Yields:
        Path: Temporary directory path that gets cleaned up after test
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def sample_wav_file(temp_directory: Path) -> Path:
    """
    Create a sample WAV file for testing.

    Creates a 1-second stereo WAV file with 44.1kHz sample rate.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the created WAV file
    """
    wav_path = temp_directory / "test_sample.wav"

    # Create a simple WAV file
    sample_rate = 44100
    duration = 1.0  # 1 second
    channels = 2  # stereo
    frames = int(sample_rate * duration)

    with wave.open(str(wav_path), "wb") as wav_file:
        wav_file.setnchannels(channels)
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)

        # Generate simple sine wave data
        frequency = 440.0  # A4 note
        amplitude = 0.5

        for i in range(frames):
            # Generate stereo samples
            sample_value = int(
                amplitude * 32767 * math.sin(2 * math.pi * frequency * i / sample_rate)
            )

            # Pack as 16-bit signed integers (little endian)
            packed_sample = struct.pack("<h", sample_value)

            # Write stereo (same sample to both channels)
            wav_file.writeframes(packed_sample * channels)

    return wav_path


@pytest.fixture
def sample_mono_wav_file(temp_directory: Path) -> Path:
    """
    Create a sample mono WAV file for testing.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the created mono WAV file
    """
    wav_path = temp_directory / "test_mono.wav"

    sample_rate = 44100
    duration = 0.5  # 0.5 seconds
    channels = 1  # mono
    frames = int(sample_rate * duration)

    with wave.open(str(wav_path), "wb") as wav_file:
        wav_file.setnchannels(channels)
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)

        # Generate simple sine wave data
        frequency = 880.0  # A5 note
        amplitude = 0.3

        for i in range(frames):
            sample_value = int(
                amplitude * 32767 * math.sin(2 * math.pi * frequency * i / sample_rate)
            )
            packed_sample = struct.pack("<h", sample_value)
            wav_file.writeframes(packed_sample)

    return wav_path


@pytest.fixture
def sample_24bit_wav_file(temp_directory: Path) -> Path:
    """
    Create a sample 24-bit WAV file for testing.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the created 24-bit WAV file
    """
    wav_path = temp_directory / "test_24bit.wav"

    sample_rate = 48000
    duration = 0.25  # 0.25 seconds
    channels = 2  # stereo
    frames = int(sample_rate * duration)

    with wave.open(str(wav_path), "wb") as wav_file:
        wav_file.setnchannels(channels)
        wav_file.setsampwidth(3)  # 24-bit
        wav_file.setframerate(sample_rate)

        # Generate simple sine wave data
        frequency = 1000.0  # 1kHz
        amplitude = 0.4

        for i in range(frames):
            sample_value = int(
                amplitude
                * 8388607
                * math.sin(2 * math.pi * frequency * i / sample_rate)
            )

            # Pack as 24-bit signed integer (little endian)
            # Note: Python's wave module handles 24-bit packing
            packed_sample = struct.pack("<i", sample_value)[:3]  # Take only 3 bytes

            # Write stereo
            wav_file.writeframes(packed_sample * channels)

    return wav_path


@pytest.fixture
def invalid_wav_file(temp_directory: Path) -> Path:
    """
    Create an invalid WAV file for testing error handling.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the invalid WAV file
    """
    invalid_path = temp_directory / "invalid.wav"

    # Write invalid data that looks like it might be a WAV file
    with open(invalid_path, "wb") as f:
        f.write(b"RIFF")  # Start of WAV header
        f.write(b"invalid data that is not a proper WAV file")

    return invalid_path


@pytest.fixture
def empty_wav_file(temp_directory: Path) -> Path:
    """
    Create an empty WAV file for testing error handling.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the empty WAV file
    """
    empty_path = temp_directory / "empty.wav"
    empty_path.touch()  # Create empty file
    return empty_path


@pytest.fixture
def wav_files_different_formats(temp_directory: Path) -> dict[str, Path]:
    """
    Create WAV files with different sample rates and channel configurations.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        dict: Dictionary mapping format description to file path
    """
    files = {}

    # Different configurations to test
    configs = [
        ("8kHz_mono", 8000, 1, 0.1),
        ("16kHz_stereo", 16000, 2, 0.1),
        ("22kHz_mono", 22050, 1, 0.1),
        ("48kHz_stereo", 48000, 2, 0.1),
        ("96kHz_mono", 96000, 1, 0.05),  # Shorter for high sample rate
    ]

    for name, sample_rate, channels, duration in configs:
        wav_path = temp_directory / f"{name}.wav"
        frames = int(sample_rate * duration)

        with wave.open(str(wav_path), "wb") as wav_file:
            wav_file.setnchannels(channels)
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)

            # Generate simple tone
            frequency = 440.0
            amplitude = 0.3

            for i in range(frames):
                sample_value = int(
                    amplitude
                    * 32767
                    * math.sin(2 * math.pi * frequency * i / sample_rate)
                )
                packed_sample = struct.pack("<h", sample_value)
                wav_file.writeframes(packed_sample * channels)

        files[name] = wav_path

    return files


@pytest.fixture
def wav_file_metadata() -> dict[str, dict[str, Any]]:
    """
    Provide expected metadata for test WAV files.

    Returns:
        dict: Expected metadata values for different test files
    """
    return {
        "test_sample.wav": {
            "frames": 44100,
            "samplerate": 44100,
            "channels": 2,
            "duration": 1.0,
            "format": "WAV",
            "subtype": "PCM_16",
            "endian": "FILE",
        },
        "test_mono.wav": {
            "frames": 22050,
            "samplerate": 44100,
            "channels": 1,
            "duration": 0.5,
            "format": "WAV",
            "subtype": "PCM_16",
            "endian": "FILE",
        },
        "test_24bit.wav": {
            "frames": 12000,
            "samplerate": 48000,
            "channels": 2,
            "duration": 0.25,
            "format": "WAV",
            "subtype": "PCM_24",
            "endian": "FILE",
        },
    }


@pytest.fixture
def audio_file_for_benchmark(temp_directory: Path) -> Path:
    """
    Create a larger audio file for performance benchmarking.

    Args:
        temp_directory: Temporary directory fixture

    Returns:
        Path: Path to the benchmark audio file
    """
    wav_path = temp_directory / "benchmark.wav"

    sample_rate = 44100
    duration = 10.0  # 10 seconds for benchmarking
    channels = 2
    frames = int(sample_rate * duration)

    with wave.open(str(wav_path), "wb") as wav_file:
        wav_file.setnchannels(channels)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)

        # Generate more complex waveform for benchmarking
        for i in range(frames):
            # Mix of multiple frequencies
            sample_value = 0
            for freq in [440, 880, 1320]:  # Harmonic series
                sample_value += 0.2 * math.sin(2 * math.pi * freq * i / sample_rate)

            sample_value = int(sample_value * 32767)
            packed_sample = struct.pack("<h", sample_value)
            wav_file.writeframes(packed_sample * channels)

    return wav_path


# Utility functions for tests
def assert_audio_info_valid(info, expected_metadata: dict[str, Any] | None = None):
    """
    Assert that an audio info object is valid and optionally matches expected metadata.

    Args:
        info: Audio info object to validate
        expected_metadata: Optional dictionary of expected values
    """
    # Basic validation
    assert hasattr(info, "frames"), "Info should have frames attribute"
    assert hasattr(info, "samplerate"), "Info should have samplerate attribute"
    assert hasattr(info, "channels"), "Info should have channels attribute"
    assert hasattr(info, "duration"), "Info should have duration attribute"
    assert hasattr(info, "format"), "Info should have format attribute"
    assert hasattr(info, "subtype"), "Info should have subtype attribute"

    # Type validation
    assert isinstance(info.frames, int), (
        f"frames should be int, got {type(info.frames)}"
    )
    assert isinstance(info.samplerate, int), (
        f"samplerate should be int, got {type(info.samplerate)}"
    )
    assert isinstance(info.channels, int), (
        f"channels should be int, got {type(info.channels)}"
    )
    assert isinstance(info.duration, float), (
        f"duration should be float, got {type(info.duration)}"
    )
    assert isinstance(info.format, str), (
        f"format should be str, got {type(info.format)}"
    )
    assert isinstance(info.subtype, str), (
        f"subtype should be str, got {type(info.subtype)}"
    )

    # Value validation
    assert info.frames >= 0, f"frames should be non-negative, got {info.frames}"
    assert info.samplerate > 0, f"samplerate should be positive, got {info.samplerate}"
    assert info.channels > 0, f"channels should be positive, got {info.channels}"
    assert info.duration >= 0, f"duration should be non-negative, got {info.duration}"

    # Duration calculation validation
    expected_duration = info.frames / info.samplerate
    assert abs(info.duration - expected_duration) < 1e-6, (
        f"Duration calculation incorrect: got {info.duration}, expected {expected_duration}"
    )

    # Optional metadata validation
    if expected_metadata:
        for key, expected_value in expected_metadata.items():
            if hasattr(info, key):
                actual_value = getattr(info, key)
                assert actual_value == expected_value, (
                    f"Expected {key}={expected_value}, got {actual_value}"
                )
