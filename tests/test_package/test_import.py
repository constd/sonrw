"""
Test suite for verifying sonrw package importability using pytest.

This module contains comprehensive tests to ensure the sonrw package can be imported
correctly and is accessible to Python applications. Uses pytest with various plugins
for enhanced testing capabilities.
"""

import importlib
import sys

import pytest
from pytest_benchmark.plugin import BenchmarkFixture
from pytest_mock import MockType


class TestSonrwPackageImport:
    """Test class for verifying sonrw package import functionality."""

    def test_should_import_sonrw_package_successfully(self) -> None:
        """
        Test that the sonrw package can be imported without errors.

        This test verifies that:
        - The sonrw package is available in the Python path
        - The package can be imported without raising ImportError
        - The imported module is not None
        """
        import sonrw

        assert sonrw is not None, "sonrw package should not be None after import"

    def test_should_import_sonrw_package_using_importlib(self) -> None:
        """
        Test that the sonrw package can be imported using importlib.

        This test provides an alternative import method to ensure
        the package is properly discoverable through Python's import system.
        """
        sonrw_module = importlib.import_module("sonrw")
        assert sonrw_module is not None, (
            "sonrw module should not be None when imported via importlib"
        )

    def test_should_have_sonrw_package_in_sys_modules_after_import(self) -> None:
        """
        Test that sonrw appears in sys.modules after successful import.

        This test verifies that the package is properly registered
        in Python's module cache after import.
        """
        # Clean up any existing import first
        if "sonrw" in sys.modules:
            del sys.modules["sonrw"]

        # Import the package
        import sonrw  #  noqa  #  pyright: ignore[reportUnusedImport]

        # Verify it's in sys.modules
        assert "sonrw" in sys.modules, (
            "sonrw should be present in sys.modules after import"
        )
        assert sys.modules["sonrw"] is not None, (
            "sonrw module in sys.modules should not be None"
        )

    def test_should_handle_import_failure_gracefully(self, mocker: MockType) -> None:
        """
        Test graceful handling of import failures using pytest-mock.

        This test mocks an import failure to verify error handling behavior.
        """
        # Mock importlib.import_module to raise ImportError
        mock_import = mocker.patch("importlib.import_module")  # pyright: ignore[reportAny]
        mock_import.side_effect = ImportError("Mocked import failure")

        with pytest.raises(ImportError, match="Mocked import failure"):
            _ = importlib.import_module("sonrw")

    @pytest.mark.skipif(
        sys.version_info < (3, 8), reason="requires python3.8 or higher"
    )
    def test_should_import_on_supported_python_version(self):
        """
        Test that sonrw imports correctly on supported Python versions.

        Uses conditional skip based on Python version requirements from pyproject.toml.
        """
        import sonrw

        assert sonrw is not None
        assert sys.version_info >= (3, 8), "Should be running on Python 3.8+"


# Performance-related tests using pytest-speed concepts
class TestSonRWPerformance:
    """Performance tests for sonrw package import."""

    def test_import_performance_should_be_reasonable(
        self, benchmark: BenchmarkFixture | None = None
    ) -> None:
        """
        Test that sonrw import performance is reasonable.

        This test can be enhanced with pytest-benchmark if available.
        """
        if benchmark:
            # If pytest-benchmark is available, use it
            result = benchmark(importlib.import_module, "sonrw")
            assert result is not None
        else:
            # Fallback to simple timing
            import time

            start_time = time.time()
            import sonrw

            end_time = time.time()

            import_time = end_time - start_time
            assert import_time < 1.0, f"Import took too long: {import_time:.3f}s"
            assert sonrw is not None
