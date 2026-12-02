"""2026-12-02, sweep 6: BIFROST_LOOP_TRUST_L0_OVERRIDE skipped the Owner's trust
matrix wherever it was set, and PROD's harness takes its environment from a
Secret nobody could inspect. Inside a cluster it is now ignored; on a
developer's machine (the control) it still works."""

from bifrost_research.copilot.harness import trust_gate


def test_override_is_ignored_inside_a_cluster(monkeypatch):
    monkeypatch.setenv("BIFROST_LOOP_TRUST_L0_OVERRIDE", "1")
    monkeypatch.setenv("KUBERNETES_SERVICE_HOST", "10.43.0.1")
    assert trust_gate.trust_override_active() is False


def test_override_still_works_on_a_developer_machine(monkeypatch):
    monkeypatch.setenv("BIFROST_LOOP_TRUST_L0_OVERRIDE", "1")
    monkeypatch.delenv("KUBERNETES_SERVICE_HOST", raising=False)
    assert trust_gate.trust_override_active() is True
