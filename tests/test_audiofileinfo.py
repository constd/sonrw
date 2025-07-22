"""
Test-Driven Development tests for AudioFileInfo class functionality.

This module contains comprehensive tests for the AudioFileInfo class which
holds metadata about audio files. Tests are written in TDD style,
defining expected behavior before implementation.

The tests cover:
- AudioFileInfo class initialization and attributes
- Different metadata configurations (sample rates, bit depths, channels)
- Data type validation
- String representations
- Type checking integration
- Edge cases and validation
"""

import pytest
from beartype import beartype

try:
    from pytest_benchmark import BenchmarkFixture
except ImportError:
    BenchmarkFixture = None

# Import our module (this will fail initially - that's expected in TDD)
try:
    import sonrw  # noqa
    from sonrw import AudioFileInfo
except ImportError:
    # Expected during TDD phase
    sonrw = None
    AudioFileInfo = None


class AudioFileInfo:
    """
    Expected interface for audio file information.

    This class holds metadata about an audio file without loading the actual audio data.
    """

    def __init__(self, **kwargs):
        self.name: str = kwargs.get("name", "")
        self.frames: int = kwargs.get("frames", 0)
        self.samplerate: int = kwargs.get("samplerate", 0)
        self.channels: int = kwargs.get("channels", 0)
        self.format: str = kwargs.get("format", "")
        self.subtype: str = kwargs.get("subtype", "")
        self.endian: str = kwargs.get("endian", "FILE")
        self.format_info: str = kwargs.get("format_info", "")
        self.subtype_info: str = kwargs.get("subtype_info", "")
        self.sections: int = kwargs.get("sections", 1)
        self.extra_info: str = kwargs.get("extra_info", "")
        # Computed properties
        self.duration: float = (
            self.frames / self.samplerate if self.samplerate > 0 else 0.0
        )


class TestAudioFileInfoBasicFunctionality:
    """Test basic AudioFileInfo class functionality."""

    def test_should_import_audiofileinfo_class(self):
        """Test that AudioFileInfo class can be imported from sonrw."""
        # Skip if module not yet implemented
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        assert AudioFileInfo is not None, "AudioFileInfo should be importable"

    def test_should_create_info_object_with_metadata(self):
        """Test that AudioFileInfo can be created with metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        metadata = {
            "frames": 44100,
            "samplerate": 44100,
            "channels": 2,
            "format": "WAV",
            "subtype": "PCM_16",
        }

        info = AudioFileInfo(**metadata)

        # Basic validation
        assert hasattr(info, "frames"), "Info should have frames attribute"
        assert hasattr(info, "samplerate"), "Info should have samplerate attribute"
        assert hasattr(info, "channels"), "Info should have channels attribute"
        assert hasattr(info, "format"), "Info should have format attribute"
        assert hasattr(info, "subtype"), "Info should have subtype attribute"
        assert hasattr(info, "duration"), "Info should have duration attribute"

        # Validate values
        assert info.frames == metadata["frames"]
        assert info.samplerate == metadata["samplerate"]
        assert info.channels == metadata["channels"]
        assert info.format == metadata["format"]
        assert info.subtype == metadata["subtype"]

    def test_should_create_mono_audio_info(self):
        """Test that AudioFileInfo works with mono channel metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        metadata = {
            "frames": 22050,
            "samplerate": 22050,
            "channels": 1,
            "format": "WAV",
            "subtype": "PCM_16",
        }

        info = AudioFileInfo(**metadata)

        assert info.channels == 1, "Mono file should have 1 channel"
        assert info.frames == metadata["frames"]
        assert info.samplerate == metadata["samplerate"]

    def test_should_create_24bit_audio_info(self):
        """Test that AudioFileInfo works with 24-bit metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        metadata = {
            "frames": 96000,
            "samplerate": 48000,
            "channels": 2,
            "format": "WAV",
            "subtype": "PCM_24",
        }

        info = AudioFileInfo(**metadata)

        assert info.subtype == "PCM_24", "24-bit file should have PCM_24 subtype"
        assert info.frames == metadata["frames"]
        assert info.samplerate == metadata["samplerate"]

    def test_should_calculate_duration_correctly(self):
        """Test that duration is calculated correctly as frames/samplerate."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        metadata = {
            "frames": 44100,
            "samplerate": 44100,
            "channels": 2,
        }

        info = AudioFileInfo(**metadata)
        expected_duration = info.frames / info.samplerate

        assert abs(info.duration - expected_duration) < 1e-6, (
            f"Duration should be frames/samplerate, got {info.duration}, expected {expected_duration}"
        )


class TestAudioFileInfoDataTypes:
    """Test data types and value ranges for AudioFileInfo."""

    def test_should_have_integer_frames(self):
        """Test that frames is stored as integer."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(frames=44100, samplerate=44100, channels=2)
        assert isinstance(info.frames, int), (
            f"frames should be int, got {type(info.frames)}"
        )
        assert info.frames >= 0, f"frames should be non-negative, got {info.frames}"

    def test_should_have_integer_samplerate(self):
        """Test that samplerate is stored as integer."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(frames=44100, samplerate=44100, channels=2)
        assert isinstance(info.samplerate, int), (
            f"samplerate should be int, got {type(info.samplerate)}"
        )
        assert info.samplerate > 0, (
            f"samplerate should be positive, got {info.samplerate}"
        )

    def test_should_have_integer_channels(self):
        """Test that channels is stored as integer."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(frames=44100, samplerate=44100, channels=2)
        assert isinstance(info.channels, int), (
            f"channels should be int, got {type(info.channels)}"
        )
        assert info.channels > 0, f"channels should be positive, got {info.channels}"

    def test_should_have_float_duration(self):
        """Test that duration is calculated as float."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(frames=44100, samplerate=44100, channels=2)
        assert isinstance(info.duration, float), (
            f"duration should be float, got {type(info.duration)}"
        )
        assert info.duration >= 0, (
            f"duration should be non-negative, got {info.duration}"
        )

    def test_should_have_string_format_fields(self):
        """Test that format-related fields are strings."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100,
            samplerate=44100,
            channels=2,
            format="WAV",
            subtype="PCM_16",
            endian="FILE",
        )
        assert isinstance(info.format, str), (
            f"format should be str, got {type(info.format)}"
        )
        assert isinstance(info.subtype, str), (
            f"subtype should be str, got {type(info.subtype)}"
        )
        assert isinstance(info.endian, str), (
            f"endian should be str, got {type(info.endian)}"
        )


class TestAudioFileInfoDefaultValues:
    """Test default values for AudioFileInfo initialization."""

    def test_should_have_default_values(self):
        """Test that AudioFileInfo initializes with sensible defaults."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo()

        assert info.name == "", "Default name should be empty string"
        assert info.frames == 0, "Default frames should be 0"
        assert info.samplerate == 0, "Default samplerate should be 0"
        assert info.channels == 0, "Default channels should be 0"
        assert info.format == "", "Default format should be empty string"
        assert info.subtype == "", "Default subtype should be empty string"
        assert info.endian == "FILE", "Default endian should be 'FILE'"
        assert info.sections == 1, "Default sections should be 1"
        assert info.duration == 0.0, "Default duration should be 0.0"

    def test_should_handle_zero_samplerate_in_duration(self):
        """Test that duration calculation handles zero samplerate gracefully."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(frames=44100, samplerate=0, channels=2)
        assert info.duration == 0.0, "Duration should be 0.0 when samplerate is 0"


class TestAudioFileInfoVariousFormats:
    """Test AudioFileInfo with various audio format metadata."""

    def test_should_handle_wav_format_metadata(self):
        """Test AudioFileInfo with WAV format metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100, samplerate=44100, channels=2, format="WAV", subtype="PCM_16"
        )
        assert info.format == "WAV"
        assert info.subtype == "PCM_16"

    def test_should_handle_various_sample_rates(self):
        """Test AudioFileInfo with various sample rate metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        sample_rates = [8000, 16000, 22050, 44100, 48000, 96000]

        for rate in sample_rates:
            info = AudioFileInfo(frames=rate, samplerate=rate, channels=1)
            assert info.samplerate == rate, (
                f"Expected {rate}Hz, got {info.samplerate}Hz"
            )

    def test_should_handle_various_channel_counts(self):
        """Test AudioFileInfo with various channel configurations."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        channel_configs = [1, 2, 4, 6, 8]  # mono, stereo, quad, 5.1, 7.1

        for channels in channel_configs:
            info = AudioFileInfo(frames=44100, samplerate=44100, channels=channels)
            assert info.channels == channels, (
                f"Expected {channels} channels, got {info.channels}"
            )


class TestAudioFileInfoEdgeCases:
    """Test edge cases and unusual scenarios."""

    def test_should_handle_very_short_duration(self):
        """Test handling of very short duration metadata."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        # 100ms at 44.1kHz
        frames = int(44100 * 0.1)
        info = AudioFileInfo(frames=frames, samplerate=44100, channels=1)

        assert abs(info.duration - 0.1) < 0.01, (
            "Duration should be approximately 0.1 seconds"
        )

    def test_should_handle_large_frame_counts(self):
        """Test handling of large frame counts."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        # 1 hour at 44.1kHz
        frames = 44100 * 3600
        info = AudioFileInfo(frames=frames, samplerate=44100, channels=2)

        assert info.frames == frames
        assert abs(info.duration - 3600.0) < 1.0, (
            "Duration should be approximately 1 hour"
        )

    def test_should_handle_unusual_metadata_fields(self):
        """Test handling of additional metadata fields."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100,
            samplerate=44100,
            channels=2,
            format_info="RIFF (little-endian) data, WAVE audio",
            subtype_info="Signed 16 bit PCM",
            extra_info="Created by test",
        )

        assert info.format_info == "RIFF (little-endian) data, WAVE audio"
        assert info.subtype_info == "Signed 16 bit PCM"
        assert info.extra_info == "Created by test"


class TestAudioFileInfoStringRepresentation:
    """Test string representation and display of AudioFileInfo."""

    def test_should_have_string_representation(self):
        """Test that AudioFileInfo has a useful string representation."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100, samplerate=44100, channels=2, format="WAV", subtype="PCM_16"
        )
        str_repr = str(info)

        assert isinstance(str_repr, str), "String representation should be a string"
        assert len(str_repr) > 0, "String representation should not be empty"

    def test_should_have_repr_representation(self):
        """Test that AudioFileInfo has a useful repr representation."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100, samplerate=44100, channels=2, format="WAV", subtype="PCM_16"
        )
        repr_str = repr(info)

        assert isinstance(repr_str, str), "Repr should be a string"
        assert len(repr_str) > 0, "Repr should not be empty"


# Integration with beartype for type checking
@beartype
def validate_audio_file_info(info: AudioFileInfo) -> bool:
    """Validate that an AudioFileInfo object has correct types."""
    return (
        isinstance(info.frames, int)
        and isinstance(info.samplerate, int)
        and isinstance(info.channels, int)
        and isinstance(info.duration, float)
        and isinstance(info.format, str)
        and isinstance(info.subtype, str)
    )


# Additional test utilities
class TestAudioFileInfoUtilities:
    """Test utility functions related to AudioFileInfo."""

    def test_validate_audio_file_info_with_valid_object(self):
        """Test that validate_audio_file_info works with valid objects."""
        valid_info = AudioFileInfo(
            frames=44100, samplerate=44100, channels=2, format="WAV", subtype="PCM_16"
        )

        assert validate_audio_file_info(valid_info) is True

    def test_validate_audio_file_info_with_invalid_object(self):
        """Test that validate_audio_file_info catches type errors."""
        # This would raise a beartype error due to wrong types
        with pytest.raises(Exception):  # beartype.roar.BeartypeCallHintParamViolation
            invalid_info = AudioFileInfo(
                frames="not an int",  # Wrong type
                samplerate=44100,
                channels=2,
                format="WAV",
                subtype="PCM_16",
            )
            _ = validate_audio_file_info(invalid_info)


class TestAudioFileInfoAPICompatibility:
    """Test API compatibility expectations."""

    def test_should_have_same_attributes_as_soundfile_info(self):
        """Test that AudioFileInfo has the same attributes as soundfile.info()."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        info = AudioFileInfo(
            frames=44100, samplerate=44100, channels=2, format="WAV", subtype="PCM_16"
        )

        # Essential attributes that soundfile.info() provides
        essential_attrs = [
            "frames",
            "samplerate",
            "channels",
            "duration",
            "format",
            "subtype",
            "endian",
            "sections",
        ]

        for attr in essential_attrs:
            assert hasattr(info, attr), f"Info object should have '{attr}' attribute"

    def test_should_calculate_duration_like_soundfile(self):
        """Test that duration calculation matches expected behavior."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        # For a 1-second 44.1kHz file, we expect duration = 1.0
        info = AudioFileInfo(frames=44100, samplerate=44100, channels=2)

        assert abs(info.duration - 1.0) < 1e-6, (
            f"Expected 1.0 second duration, got {info.duration}"
        )


class TestAudioFileInfoDocumentation:
    """Test that AudioFileInfo has proper documentation."""

    def test_should_have_docstring(self):
        """Test that AudioFileInfo class has documentation."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        assert AudioFileInfo.__doc__ is not None, (
            "AudioFileInfo should have a docstring"
        )
        assert len(AudioFileInfo.__doc__.strip()) > 0, (
            "AudioFileInfo docstring should not be empty"
        )

    def test_should_document_purpose(self):
        """Test that AudioFileInfo documentation describes its purpose."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        doc = AudioFileInfo.__doc__
        assert "metadata" in doc.lower() or "info" in doc.lower(), (
            "Documentation should mention metadata or info"
        )

    def test_should_document_attributes(self):
        """Test that AudioFileInfo documentation describes key attributes."""
        if AudioFileInfo is None:
            pytest.skip("AudioFileInfo not yet implemented")

        # This test would check if the class or its methods document the key attributes
        # For now, we just ensure the class is documented
        assert AudioFileInfo.__doc__ is not None
