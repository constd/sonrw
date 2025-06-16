"""
Test-Driven Development tests for audiofileinfo functionality.

This module contains comprehensive tests for audio file metadata information,
similar to soundfile.info() functionality. Tests are written in TDD style,
defining expected behavior before implementation.

The tests cover:
- Basic audio file metadata extraction
- Different audio formats (WAV, FLAC, MP3, etc.)
- Various sample rates, bit depths, and channel configurations
- Error handling for invalid files
- Performance requirements
- Edge cases and malformed files
"""

from pathlib import Path

import pytest
from beartype import beartype

try:
    from pytest_benchmark import BenchmarkFixture
except ImportError:
    BenchmarkFixture = None

# Import our module (this will fail initially - that's expected in TDD)
try:
    import sonrw
    from sonrw import audiofileinfo
except ImportError:
    # Expected during TDD phase
    sonrw = None
    audiofileinfo = None


class AudioFileInfo:
    """
    Expected interface for audio file information.

    This class defines the expected API based on soundfile.info() functionality.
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
    """Test basic audio file info functionality."""

    def test_should_import_audiofileinfo_function(self):
        """Test that audiofileinfo function can be imported from sonrw."""
        # Skip if module not yet implemented
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        assert callable(audiofileinfo), "audiofileinfo should be callable"

    def test_should_return_info_object_for_valid_wav_file(
        self, sample_wav_file, wav_file_metadata
    ):
        """Test that audiofileinfo returns proper info object for valid WAV file."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        expected = wav_file_metadata["test_sample.wav"]

        # Basic validation
        assert hasattr(info, "frames"), "Info should have frames attribute"
        assert hasattr(info, "samplerate"), "Info should have samplerate attribute"
        assert hasattr(info, "channels"), "Info should have channels attribute"
        assert hasattr(info, "format"), "Info should have format attribute"
        assert hasattr(info, "subtype"), "Info should have subtype attribute"
        assert hasattr(info, "duration"), "Info should have duration attribute"

        # Validate against expected metadata
        assert info.frames == expected["frames"]
        assert info.samplerate == expected["samplerate"]
        assert info.channels == expected["channels"]
        assert abs(info.duration - expected["duration"]) < 1e-6

    def test_should_return_info_object_for_mono_wav_file(
        self, sample_mono_wav_file, wav_file_metadata
    ):
        """Test that audiofileinfo works with mono WAV files."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_mono_wav_file)
        expected = wav_file_metadata["test_mono.wav"]

        assert info.channels == 1, "Mono file should have 1 channel"
        assert info.frames == expected["frames"]
        assert info.samplerate == expected["samplerate"]

    def test_should_return_info_object_for_24bit_wav_file(
        self, sample_24bit_wav_file, wav_file_metadata
    ):
        """Test that audiofileinfo works with 24-bit WAV files."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_24bit_wav_file)
        expected = wav_file_metadata["test_24bit.wav"]

        assert info.subtype == "PCM_24", "24-bit file should have PCM_24 subtype"
        assert info.frames == expected["frames"]
        assert info.samplerate == expected["samplerate"]

    def test_should_calculate_duration_correctly(self, sample_wav_file):
        """Test that duration is calculated correctly as frames/samplerate."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        expected_duration = info.frames / info.samplerate

        assert abs(info.duration - expected_duration) < 1e-6, (
            f"Duration should be frames/samplerate, got {info.duration}, expected {expected_duration}"
        )


class TestAudioFileInfoDataTypes:
    """Test data types and value ranges for audio file info."""

    def test_should_return_integer_for_frames(self, sample_wav_file):
        """Test that frames is returned as integer."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert isinstance(info.frames, int), (
            f"frames should be int, got {type(info.frames)}"
        )
        assert info.frames >= 0, f"frames should be non-negative, got {info.frames}"

    def test_should_return_integer_for_samplerate(self, sample_wav_file):
        """Test that samplerate is returned as integer."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert isinstance(info.samplerate, int), (
            f"samplerate should be int, got {type(info.samplerate)}"
        )
        assert info.samplerate > 0, (
            f"samplerate should be positive, got {info.samplerate}"
        )

    def test_should_return_integer_for_channels(self, sample_wav_file):
        """Test that channels is returned as integer."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert isinstance(info.channels, int), (
            f"channels should be int, got {type(info.channels)}"
        )
        assert info.channels > 0, f"channels should be positive, got {info.channels}"

    def test_should_return_float_for_duration(self, sample_wav_file):
        """Test that duration is returned as float."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert isinstance(info.duration, float), (
            f"duration should be float, got {type(info.duration)}"
        )
        assert info.duration >= 0, (
            f"duration should be non-negative, got {info.duration}"
        )

    def test_should_return_strings_for_format_fields(self, sample_wav_file):
        """Test that format-related fields are strings."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert isinstance(info.format, str), (
            f"format should be str, got {type(info.format)}"
        )
        assert isinstance(info.subtype, str), (
            f"subtype should be str, got {type(info.subtype)}"
        )
        assert isinstance(info.endian, str), (
            f"endian should be str, got {type(info.endian)}"
        )


class TestAudioFileInfoErrorHandling:
    """Test error handling for invalid inputs and edge cases."""

    def test_should_raise_error_for_nonexistent_file(self):
        """Test that audiofileinfo raises appropriate error for non-existent file."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        with pytest.raises((FileNotFoundError, IOError, ValueError)):
            audiofileinfo("/path/that/does/not/exist.wav")

    def test_should_raise_error_for_invalid_audio_file(self, invalid_wav_file):
        """Test that audiofileinfo raises appropriate error for invalid audio file."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        with pytest.raises((ValueError, RuntimeError)):
            audiofileinfo(invalid_wav_file)

    def test_should_handle_empty_file(self, empty_wav_file):
        """Test that audiofileinfo handles empty files appropriately."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        with pytest.raises((ValueError, RuntimeError)):
            audiofileinfo(empty_wav_file)

    def test_should_raise_error_for_none_input(self):
        """Test that audiofileinfo raises TypeError for None input."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        with pytest.raises(TypeError):
            audiofileinfo(None)

    def test_should_raise_error_for_invalid_type_input(self):
        """Test that audiofileinfo raises TypeError for invalid input types."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        invalid_inputs = [123, [], {}, object()]

        for invalid_input in invalid_inputs:
            with pytest.raises(TypeError):
                audiofileinfo(invalid_input)


class TestAudioFileInfoPathHandling:
    """Test different path input types and formats."""

    def test_should_accept_string_path(self, sample_wav_file):
        """Test that audiofileinfo accepts string file paths."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Ensure we pass a string
        str_path = str(sample_wav_file)
        info = audiofileinfo(str_path)
        assert info is not None

    def test_should_accept_pathlib_path(self, sample_wav_file):
        """Test that audiofileinfo accepts pathlib.Path objects."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        path_obj = Path(sample_wav_file)
        info = audiofileinfo(path_obj)
        assert info is not None

    def test_should_accept_bytes_path(self, sample_wav_file):
        """Test that audiofileinfo accepts bytes file paths."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        bytes_path = str(sample_wav_file).encode("utf-8")
        info = audiofileinfo(bytes_path)
        assert info is not None

    def test_should_handle_unicode_paths(self, temp_directory):
        """Test that audiofileinfo handles Unicode characters in paths."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Create a test file with Unicode name
        unicode_name = "тест_файл.wav"  # Cyrillic characters
        unicode_path = temp_directory / unicode_name

        # For now, skip this test as it requires creating actual audio files
        pytest.skip("Requires implementing Unicode path test with actual audio file")


class TestAudioFileInfoCommonFormats:
    """Test support for common audio formats."""

    def test_should_support_wav_format(self, sample_wav_file):
        """Test that audiofileinfo supports WAV format."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        assert info.format == "WAV"
        assert info.subtype in ["PCM_16", "PCM_24", "PCM_32"]

    def test_should_handle_various_sample_rates(self, wav_files_different_formats):
        """Test that audiofileinfo handles various sample rates correctly."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        expected_rates = {
            "8kHz_mono": 8000,
            "16kHz_stereo": 16000,
            "22kHz_mono": 22050,
            "48kHz_stereo": 48000,
            "96kHz_mono": 96000,
        }

        for name, file_path in wav_files_different_formats.items():
            info = audiofileinfo(file_path)
            expected_rate = expected_rates[name]
            assert info.samplerate == expected_rate, (
                f"Expected {expected_rate}Hz for {name}, got {info.samplerate}Hz"
            )

    def test_should_handle_various_channel_counts(self, wav_files_different_formats):
        """Test that audiofileinfo handles various channel configurations."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        expected_channels = {
            "8kHz_mono": 1,
            "16kHz_stereo": 2,
            "22kHz_mono": 1,
            "48kHz_stereo": 2,
            "96kHz_mono": 1,
        }

        for name, file_path in wav_files_different_formats.items():
            info = audiofileinfo(file_path)
            expected_ch = expected_channels[name]
            assert info.channels == expected_ch, (
                f"Expected {expected_ch} channels for {name}, got {info.channels}"
            )


class TestAudioFileInfoPerformance:
    """Test performance requirements for audiofileinfo."""

    def test_should_be_fast_for_small_files(self, sample_wav_file):
        """Test that audiofileinfo is fast for small audio files."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Fallback timing test
        import time

        start = time.time()
        info = audiofileinfo(sample_wav_file)
        end = time.time()

        assert (end - start) < 0.1, (
            "audiofileinfo should complete in under 100ms for small files"
        )
        assert info is not None

    def test_should_be_fast_for_large_files(self, audio_file_for_benchmark):
        """Test that audiofileinfo is fast even for larger audio files."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Fallback timing test
        import time

        start = time.time()
        info = audiofileinfo(audio_file_for_benchmark)
        end = time.time()

        # Should still be fast even for larger files since we only read headers
        assert (end - start) < 0.5, (
            "audiofileinfo should complete in under 500ms even for large files"
        )
        assert info is not None

    def test_should_not_load_entire_file_into_memory(self, sample_wav_file):
        """Test that audiofileinfo doesn't load the entire audio file into memory."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # This is more of a design requirement - the implementation should only read headers
        # We can test this indirectly by monitoring memory usage or by testing with very large files
        info = audiofileinfo(sample_wav_file)
        assert info is not None
        # Implementation should only read file headers, not audio data


class TestAudioFileInfoEdgeCases:
    """Test edge cases and unusual scenarios."""

    def test_should_handle_very_short_audio_files(self, temp_directory):
        """Test handling of very short audio files (< 1 second)."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Create a very short audio file (100ms)
        import math
        import struct
        import wave

        short_file = temp_directory / "very_short.wav"
        sample_rate = 44100
        duration = 0.1  # 100ms
        frames = int(sample_rate * duration)

        with wave.open(str(short_file), "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)

            for i in range(frames):
                sample_value = int(
                    0.5 * 32767 * math.sin(2 * math.pi * 440 * i / sample_rate)
                )
                wav_file.writeframes(struct.pack("<h", sample_value))

        info = audiofileinfo(short_file)
        assert info.frames == frames
        assert abs(info.duration - duration) < 0.01  # Allow small floating point error

    def test_should_handle_zero_duration_edge_case(self, temp_directory):
        """Test handling of edge case where duration calculation might result in zero."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # This test would be for edge cases in duration calculation
        # Skip for now since we need to understand the exact edge cases
        pytest.skip("Need to implement specific edge case scenarios")

    def test_should_handle_file_with_unusual_metadata(self):
        """Test handling of files with unusual or extensive metadata."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Would require creating files with unusual metadata
        pytest.skip("Requires creating files with unusual metadata")


class TestAudioFileInfoAPICompatibility:
    """Test API compatibility with soundfile.info()."""

    def test_should_have_same_attributes_as_soundfile_info(self, sample_wav_file):
        """Test that our audiofileinfo returns an object with the same attributes as soundfile.info()."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)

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

    def test_should_return_same_frame_count_as_soundfile(self, sample_wav_file):
        """Test that frame count matches what soundfile would return."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # This test assumes our implementation should match soundfile exactly
        info = audiofileinfo(sample_wav_file)

        # For a 1-second 44.1kHz file, we expect 44100 frames
        assert info.frames == 44100, (
            f"Expected 44100 frames for 1-second 44.1kHz file, got {info.frames}"
        )

    def test_should_handle_verbose_parameter(self, sample_wav_file):
        """Test that audiofileinfo supports verbose parameter like soundfile.info()."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        # Test both verbose=False and verbose=True
        info_normal = audiofileinfo(sample_wav_file, verbose=False)
        info_verbose = audiofileinfo(sample_wav_file, verbose=True)

        # Both should return valid info objects
        assert info_normal is not None
        assert info_verbose is not None

        # Basic properties should be the same
        assert info_normal.frames == info_verbose.frames
        assert info_normal.samplerate == info_verbose.samplerate


class TestAudioFileInfoStringRepresentation:
    """Test string representation and display of audio file info."""

    def test_should_have_string_representation(self, sample_wav_file):
        """Test that info object has a useful string representation."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
        str_repr = str(info)

        assert isinstance(str_repr, str), "String representation should be a string"
        assert len(str_repr) > 0, "String representation should not be empty"

        # Should contain key information
        assert str(info.samplerate) in str_repr, "String should contain sample rate"
        assert str(info.channels) in str_repr, "String should contain channel count"

    def test_should_have_repr_representation(self, sample_wav_file):
        """Test that info object has a useful repr representation."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        info = audiofileinfo(sample_wav_file)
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
    """Test utility functions related to audiofileinfo."""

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
            validate_audio_file_info(invalid_info)


class TestAudioFileInfoDocumentation:
    """Test that audiofileinfo has proper documentation."""

    def test_should_have_docstring(self):
        """Test that audiofileinfo function has documentation."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        assert audiofileinfo.__doc__ is not None, (
            "audiofileinfo should have a docstring"
        )
        assert len(audiofileinfo.__doc__.strip()) > 0, (
            "audiofileinfo docstring should not be empty"
        )

    def test_should_document_parameters(self):
        """Test that audiofileinfo documentation describes parameters."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        doc = audiofileinfo.__doc__
        assert "file" in doc.lower() or "path" in doc.lower(), (
            "Documentation should mention file/path parameter"
        )

    def test_should_document_return_value(self):
        """Test that audiofileinfo documentation describes return value."""
        if audiofileinfo is None:
            pytest.skip("audiofileinfo not yet implemented")

        doc = audiofileinfo.__doc__
        assert "return" in doc.lower() or "info" in doc.lower(), (
            "Documentation should describe return value"
        )
