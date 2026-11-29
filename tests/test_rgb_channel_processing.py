import numpy as np
import pytest

from imagelab.application.processing import ProcessController, ProcessValidationError
from imagelab.core.catalog import PROCESS_CATALOG
from imagelab.core.models import ImageDocument, ImageMode


@pytest.mark.parametrize("channel", ["R", "G", "B"])
def test_channel_edit_preserves_other_channels_and_original(channel: str) -> None:
    pixels = np.full((5, 5, 3), 80, dtype=np.uint8)
    original = ImageDocument(data=pixels, mode=ImageMode.RGB)
    controller = ProcessController(PROCESS_CATALOG)
    report = controller.execute(original, "threshold", {"k": 100}, channel=channel)
    expected = pixels.copy()
    expected[..., ("R", "G", "B").index(channel)] = 0
    np.testing.assert_array_equal(report.result.primary.data, expected)
    np.testing.assert_array_equal(original.data, pixels)
    assert report.result.primary.mode is ImageMode.RGB
    assert "EXTRA" in report.result.primary_label


@pytest.mark.parametrize("channel", ["A", "", "RGB"])
def test_channel_edit_rejects_unknown_channels(channel: str) -> None:
    original = ImageDocument(data=np.zeros((3, 3, 3), dtype=np.uint8), mode=ImageMode.RGB)
    with pytest.raises(ProcessValidationError):
        ProcessController(PROCESS_CATALOG).execute(
            original, "threshold", {"k": 100}, channel=channel
        )


def test_channel_edit_rejects_grayscale_input() -> None:
    original = ImageDocument(data=np.zeros((3, 3), dtype=np.uint8), mode=ImageMode.GRAYSCALE)
    with pytest.raises(ProcessValidationError):
        ProcessController(PROCESS_CATALOG).execute(original, "threshold", {"k": 100}, channel="R")
