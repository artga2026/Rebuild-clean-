import sys; sys.path.insert(0, "src")
import pytest
from rebuild_clean import make_spec, check_request

def test_spec_has_gate_and_prompts():
    s = make_spec("MiHerramienta", ["resume un PDF en 5 puntos", "exporta a texto"])
    assert "Originality gate" in s and "resume un PDF" in s and s.count("Build me an original") == 2

def test_blocks_copying_code():
    with pytest.raises(ValueError): make_spec("X", ["copiar el código fuente"])

def test_blocks_paywall_bypass():
    assert check_request("quiero saltar el paywall")

def test_empty_features_rejected():
    with pytest.raises(ValueError): make_spec("X", ["  "])
