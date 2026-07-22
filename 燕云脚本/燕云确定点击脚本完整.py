#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================
自动点击确认按钮 - 完整版（持续运行）
=================================================================
用途：持续监控屏幕，自动点击"确认"按钮，手动停止
位置：D:\code\python\
停止：鼠标移到屏幕左上角 或 Ctrl+C
=================================================================
"""

import sys
import time
import argparse
from pathlib import Path

try:
    import pyautogui
except ImportError:
    print("[错误] 缺少依赖: pyautogui")
    print("请安装: pip install pyautogui")
    sys.exit(1)

# 安全设置：鼠标移到屏幕左上角会触发异常，防止失控
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1


class AutoClicker:
    """自动点击器核心类"""

    def __init__(self, template_path, confidence=0.8, grayscale=True,
                 check_interval=2.0, click_count=1, silent=True):
        self.template_path = Path(template_path)
        self.confidence = confidence
        self.grayscale = grayscale
        self.check_interval = check_interval
        self.click_count = click_count
        self.silent = silent  # 静默模式：未找到时不输出

        self._validate_template()
        self._check_opencv()

    def _validate_template(self):
        if not self.template_path.exists():
            print(f"[错误] 模板图片不存在: {self.template_path}")
            sys.exit(1)

    def _check_opencv(self):
        try:
            import cv2
            self.has_opencv = True
        except ImportError:
            self.has_opencv = False
            if self.confidence < 1.0:
                print("[警告] 未安装 opencv-python，将使用精确匹配")
                self.confidence = 1.0

    def find_target(self):
        try:
            kwargs = {'grayscale': self.grayscale}
            if self.has_opencv and self.confidence < 1.0:
                kwargs['confidence'] = self.confidence

            location = pyautogui.locateOnScreen(str(self.template_path), **kwargs)
            if location:
                return pyautogui.center(location)
        except pyautogui.ImageNotFoundException:
            pass
        except Exception as e:
            print(f"[错误] 图像识别异常: {e}")
        return None

    def click_at(self, x, y, times=1):
        for i in range(times):
            pyautogui.click(x, y)
            if times > 1 and i < times - 1:
                time.sleep(0.15)

    def run(self):
        print("=" * 50)
        print("  自动点击确认脚本已启动")
        print("=" * 50)
        print(f"  模板图片: {self.template_path}")
        print(f"  检测间隔: {self.check_interval}秒")
        print(f"  匹配置信度: {self.confidence}")
        print(f"  点击次数: {self.click_count}")
        print("-" * 50)
        print("  停止方式:")
        print("    1. 鼠标快速移到屏幕左上角")
        print("    2. 按 Ctrl+C")
        print("=" * 50)
        print()

        count = 0

        try:
            while True:
                center = self.find_target()

                if center:
                    count += 1
                    msg = f"[{count}] 发现目标! 位置: ({center.x}, {center.y})"
                    print(msg, end=" ")
                    self.click_at(center.x, center.y, self.click_count)
                    print("✓ 已点击")
                else:
                    if not self.silent:
                        print("[#] 未找到目标")

                time.sleep(self.check_interval)

        except pyautogui.FailSafeException:
            print("\n[!] 安全机制触发，程序已停止")
        except KeyboardInterrupt:
            print("\n[!] 用户中断，程序已停止")


def main():
    parser = argparse.ArgumentParser(
        description="持续监控并自动点击屏幕上的确认按钮",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  %(prog)s                              # 使用默认配置运行
  %(prog)s -i 1                         # 每秒检测一次
  %(prog)s -c 0.9                       # 提高匹配精度
  %(prog)s --verbose                    # 显示每次检测结果

停止方式:
  - 鼠标快速移到屏幕左上角
  - 按 Ctrl+C
        """
    )

    parser.add_argument(
        "image",
        nargs="?",
        default=r"D:\code\python\燕云脚本\confirm_btn_template.png",
        help="模板图片路径 (默认: D:\\code\\python\\燕云脚本\\confirm_btn_template.png)"
    )
    parser.add_argument(
        "-i", "--interval",
        type=float,
        default=2.0,
        help="检测间隔，单位秒 (默认: 2.0)"
    )
    parser.add_argument(
        "-c", "--confidence",
        type=float,
        default=0.8,
        help="图像匹配置信度 0.0-1.0 (默认: 0.8)"
    )
    parser.add_argument(
        "-n", "--click-count",
        type=int,
        default=1,
        help="每次发现后的点击次数 (默认: 1)"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="显示每次检测结果（包括未找到时）"
    )
    parser.add_argument(
        "--no-grayscale",
        action="store_true",
        help="禁用灰度匹配"
    )

    args = parser.parse_args()

    clicker = AutoClicker(
        template_path=args.image,
        confidence=args.confidence,
        grayscale=not args.no_grayscale,
        check_interval=args.interval,
        click_count=args.click_count,
        silent=not args.verbose
    )

    clicker.run()
    input("\n按回车键关闭窗口...")


if __name__ == "__main__":
    main()