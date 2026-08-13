import sys
import importlib
import numpy as np
from unittest.mock import patch


def test_preprocess_runs_on_cpu():
    # Simulate a CPU-only environment during import and execution so that any
    # hardcoded .cuda() call would raise an error.
    with patch('torch.cuda.is_available', return_value=False):
        module_name = 'notebooks.utils'
        if module_name in sys.modules:
            del sys.modules[module_name]
        import notebooks.utils as utils
        importlib.reload(utils)

        image = np.zeros((224, 224, 3), dtype=np.uint8)
        output = utils.preprocess(image)

    assert output.device.type == 'cpu'
