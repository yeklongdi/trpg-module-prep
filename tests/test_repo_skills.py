"""仓库根目录测试入口：运行 skills/trpg-module-prep 的全流程测试。"""

from pathlib import Path
import unittest


def load_tests(loader, standard_tests, pattern):
    repo_root = Path(__file__).resolve().parents[1]
    skill_tests = repo_root / "skills" / "trpg-module-prep" / "tests"
    suite = unittest.TestSuite()
    suite.addTests(
        loader.discover(
            start_dir=str(skill_tests),
            pattern="test_*.py",
            top_level_dir=str(skill_tests),
        )
    )
    return suite
