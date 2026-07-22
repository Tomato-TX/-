#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动点击确认按钮 - 持续运行版
================================
功能：持续监控屏幕，发现"确认"按钮后自动点击，手动停止
位置：D:\code\python\
退出：鼠标移到屏幕左上角 或 按 Ctrl+C
"""

import time
import pyautogui

# ========== 配置（一般无需修改）==========
TEMPLATE_IMAGE = r"D:\code\python\燕云脚本\confirm_btn_template.png"
CHECK_INTERVAL = 2          # 检测间隔（秒）
CONFIDENCE = 0.8              # 匹配置信度（0-1），需安装 opencv-python
CLICK_COUNT = 1               # 每次发现后的点击次数
# ==========================================

pyautogui.FAILSAFE = True  # 鼠标移到左上角可紧急停止


def main():
    print("=" * 50)
    print("  自动点击确认按钮 - 持续运行版")
    print("=" * 50)
    print(f"模板路径: {TEMPLATE_IMAGE}")
    print(f"检测间隔: {CHECK_INTERVAL}秒")
    print(f"匹配置信度: {CONFIDENCE}")
    print("-" * 50)
    print("  停止方式:")
    print("    1. 鼠标快速移到屏幕左上角")
    print("    2. 按 Ctrl+C")
    print("=" * 50)
    print()

    count = 0

    while True:
        try:
            location = pyautogui.locateOnScreen(
                TEMPLATE_IMAGE,
                confidence=CONFIDENCE,
                grayscale=True
            )

            if location:
                center = pyautogui.center(location)
                count += 1
                print(f"[{count}] 发现目标! 位置: ({center.x}, {center.y})", end=" ")

                for i in range(CLICK_COUNT):
                    pyautogui.click(center)
                    time.sleep(0.1)

                print("✓ 已点击")
            else:
                # 静默检测，不输出，避免刷屏
                pass

        except pyautogui.ImageNotFoundException:
            pass
        except pyautogui.FailSafeException:
            print("\n[!] 安全机制触发，程序已停止")
            break
        except KeyboardInterrupt:
            print("\n[!] 用户中断，程序已停止")
            break
        except Exception as e:
            print(f"\n[!] 错误: {e}")

        time.sleep(CHECK_INTERVAL)

    input("\n按回车键关闭窗口...")


if __name__ == "__main__":
    main()