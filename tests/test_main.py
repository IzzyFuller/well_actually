"""Tests for the main composition root."""

from unittest.mock import patch

from src.main import main


class TestMain:
    """Tests for the main module."""

    def test_main_creates_and_runs_app(self) -> None:
        """Main function wires up dependencies and starts server."""
        with patch("src.main.uvicorn.run") as mock_run:
            main()

            mock_run.assert_called_once()
            call_args = mock_run.call_args
            # Verify the app was passed
            assert call_args[0][0] is not None
            # Verify host and port
            assert call_args[1]["host"] == "0.0.0.0"
            assert call_args[1]["port"] == 8000
