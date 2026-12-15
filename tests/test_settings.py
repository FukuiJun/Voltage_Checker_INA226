"""設定の既定値と、前の版の設定ファイルからの読み込み。"""

import json

from battery_checker.settings import Settings


def test_defaults():
    s = Settings()
    assert s.connect_threshold_V == 2.0 and s.continuous_default is True


def test_old_default_threshold_is_upgraded(tmp_path):
    """前の版の既定値 0.5 V のままなら 2.0 V に。自分で変えた値はそのまま。"""
    p = tmp_path / "settings.json"
    p.write_text(json.dumps({"connect_threshold_V": 0.5, "stable_width_mV": 5.0}), encoding="utf-8")
    s = Settings.load(p)
    assert s.connect_threshold_V == 2.0 and s.continuous_default is True
    s.save(p)
    assert Settings.load(p).connect_threshold_V == 2.0
    p.write_text(json.dumps({"connect_threshold_V": 1.2}), encoding="utf-8")
    assert Settings.load(p).connect_threshold_V == 1.2
    # 新しい版で 0.5 V にしたものは、そのまま
    p.write_text(json.dumps({"connect_threshold_V": 0.5, "settings_version": 2}), encoding="utf-8")
    assert Settings.load(p).connect_threshold_V == 0.5
