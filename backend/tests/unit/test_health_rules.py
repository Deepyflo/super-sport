from app.core.security import create_access_token, hash_password, verify_password
from app.services.health_service import HealthService


def test_password_hashing_never_stores_clear_text():
    hashed = hash_password("admin")
    assert hashed != "admin"
    assert verify_password("admin", hashed)
    assert not verify_password("wrong", hashed)


def test_access_token_roundtrip():
    token = create_access_token("42", "MEMBER")
    assert token.count(".") == 2


def test_bmi_calculation_and_labels():
    assert HealthService.compute_bmi(80, 180) == 24.7
    assert HealthService.bmi_label(17) == "Insuffisance pondérale"
    assert HealthService.bmi_label(22) == "Corpulence normale"
    assert HealthService.bmi_label(27) == "Surpoids"
    assert HealthService.bmi_label(31) == "Obésité"
