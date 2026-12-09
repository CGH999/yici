"""启动时是否自动打开浏览器：命令行优先级 + 配置开关。"""

import unittest

from run import should_open_browser


class BrowserPolicyTest(unittest.TestCase):
    def test_command_line_on_wins(self):
        self.assertTrue(should_open_browser("on", {"open_browser": False}, frozen=True))
        self.assertTrue(should_open_browser("on", {}, frozen=False))

    def test_command_line_off_wins(self):
        self.assertFalse(should_open_browser("off", {"open_browser": True}, frozen=True))

    def test_auto_follows_config_when_frozen(self):
        self.assertTrue(should_open_browser("auto", {"open_browser": True}, frozen=True))
        self.assertFalse(should_open_browser("auto", {"open_browser": False}, frozen=True))

    def test_auto_defaults_to_true_when_key_missing(self):
        self.assertTrue(should_open_browser("auto", {}, frozen=True))

    def test_auto_never_opens_in_source_mode(self):
        self.assertFalse(should_open_browser("auto", {"open_browser": True}, frozen=False))


if __name__ == "__main__":
    unittest.main()
