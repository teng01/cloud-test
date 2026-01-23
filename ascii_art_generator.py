#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASCII 艺术生成器 - 一个有趣的小工具
可以生成各种有趣的 ASCII 艺术图案和动画效果
"""

import time
import random
import sys

class ASCIIArtGenerator:
    def __init__(self):
        self.patterns = {
            'heart': [
                "  ♥   ♥  ",
                " ♥ ♥ ♥ ♥ ",
                "  ♥ ♥ ♥  ",
                "   ♥ ♥   ",
                "    ♥    "
            ],
            'star': [
                "    *    ",
                "   ***   ",
                "  *****  ",
                "   ***   ",
                "    *    "
            ],
            'smiley': [
                "  ╔═══╗  ",
                " ║ • • ║ ",
                " ║  ^  ║ ",
                " ║ \\_/ ║ ",
                "  ╚═══╝  "
            ],
            'rocket': [
                "    /\\    ",
                "   /  \\   ",
                "  |    |  ",
                "  |    |  ",
                "  |____|  ",
                "  |    |  ",
                "  |    |  ",
                " /|    |\\ ",
                "/ |    | \\"
            ],
            'tree': [
                "    ▲    ",
                "   ▲▲▲   ",
                "  ▲▲▲▲▲  ",
                " ▲▲▲▲▲▲▲ ",
                "    ||    ",
                "    ||    "
            ],
            'cat': [
                "  /\\_/\\  ",
                " ( o.o ) ",
                "  > ^ <  ",
                " /     \\ ",
                "|       |"
            ]
        }
    
    def print_pattern(self, pattern_name):
        """打印指定的图案"""
        if pattern_name in self.patterns:
            print("\n".join(self.patterns[pattern_name]))
        else:
            print(f"未知图案: {pattern_name}")
    
    def animate_rain(self, duration=5):
        """下雨动画效果"""
        print("\n开始下雨动画... (按 Ctrl+C 停止)")
        chars = "|/\\"
        try:
            for _ in range(duration * 10):
                for i in range(10):
                    line = "".join([random.choice(chars) + " " for _ in range(30)])
                    print(line, end='\r')
                    time.sleep(0.1)
                print()
        except KeyboardInterrupt:
            print("\n动画已停止")
    
    def animate_spinner(self, message="加载中", duration=3):
        """旋转加载动画"""
        spinner_chars = "|/-\\"
        print(f"\n{message}", end="", flush=True)
        start_time = time.time()
        i = 0
        try:
            while time.time() - start_time < duration:
                print(f"\r{message} {spinner_chars[i % len(spinner_chars)]}", end="", flush=True)
                i += 1
                time.sleep(0.1)
            print(f"\r{message} ✓ 完成!")
        except KeyboardInterrupt:
            print("\n已取消")
    
    def print_colorful_text(self, text):
        """打印彩色文本（使用 ANSI 颜色代码）"""
        colors = {
            'red': '\033[91m',
            'green': '\033[92m',
            'yellow': '\033[93m',
            'blue': '\033[94m',
            'magenta': '\033[95m',
            'cyan': '\033[96m',
            'reset': '\033[0m'
        }
        color_list = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan']
        result = ""
        for i, char in enumerate(text):
            if char != ' ':
                color = colors[color_list[i % len(color_list)]]
                result += f"{color}{char}{colors['reset']}"
            else:
                result += char
        print(result)
    
    def matrix_effect(self, duration=5):
        """矩阵雨效果（简化版）"""
        print("\n矩阵效果启动... (按 Ctrl+C 停止)")
        chars = "01"
        try:
            for _ in range(duration * 10):
                for i in range(15):
                    line = "".join([random.choice(chars) for _ in range(50)])
                    print(f"\033[92m{line}\033[0m")  # 绿色
                    time.sleep(0.05)
                print("\033[15A", end="")  # 向上移动光标
        except KeyboardInterrupt:
            print("\n效果已停止")
            print("\033[15B", end="")  # 恢复光标位置
    
    def print_banner(self):
        """打印欢迎横幅"""
        banner = """
╔═══════════════════════════════════════╗
║   🎨 ASCII 艺术生成器 🎨              ║
║   有趣的小工具集合                     ║
╚═══════════════════════════════════════╝
        """
        print(banner)
    
    def interactive_menu(self):
        """交互式菜单"""
        self.print_banner()
        while True:
            print("\n" + "="*40)
            print("请选择功能:")
            print("1. 显示心形图案 ❤️")
            print("2. 显示星星图案 ⭐")
            print("3. 显示笑脸图案 😊")
            print("4. 显示火箭图案 🚀")
            print("5. 显示树形图案 🌲")
            print("6. 显示猫咪图案 🐱")
            print("7. 下雨动画 🌧️")
            print("8. 旋转加载动画 ⏳")
            print("9. 彩色文字效果 🌈")
            print("10. 矩阵效果 💚")
            print("11. 随机图案 🎲")
            print("0. 退出")
            print("="*40)
            
            choice = input("\n请输入选项 (0-11): ").strip()
            
            if choice == '0':
                print("\n感谢使用！再见！👋")
                break
            elif choice == '1':
                self.print_pattern('heart')
            elif choice == '2':
                self.print_pattern('star')
            elif choice == '3':
                self.print_pattern('smiley')
            elif choice == '4':
                self.print_pattern('rocket')
            elif choice == '5':
                self.print_pattern('tree')
            elif choice == '6':
                self.print_pattern('cat')
            elif choice == '7':
                self.animate_rain(3)
            elif choice == '8':
                self.animate_spinner("正在处理", 2)
            elif choice == '9':
                text = input("请输入要显示的文本: ")
                self.print_colorful_text(text)
            elif choice == '10':
                self.matrix_effect(3)
            elif choice == '11':
                pattern = random.choice(list(self.patterns.keys()))
                print(f"\n随机图案: {pattern}")
                self.print_pattern(pattern)
            else:
                print("无效选项，请重试！")


def main():
    generator = ASCIIArtGenerator()
    
    # 如果提供了命令行参数，直接执行
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == 'heart':
            generator.print_pattern('heart')
        elif command == 'star':
            generator.print_pattern('star')
        elif command == 'smiley':
            generator.print_pattern('smiley')
        elif command == 'rocket':
            generator.print_pattern('rocket')
        elif command == 'tree':
            generator.print_pattern('tree')
        elif command == 'cat':
            generator.print_pattern('cat')
        elif command == 'rain':
            generator.animate_rain(5)
        elif command == 'spinner':
            generator.animate_spinner("加载中", 3)
        elif command == 'matrix':
            generator.matrix_effect(5)
        elif command == 'color':
            text = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "Hello World!"
            generator.print_colorful_text(text)
        else:
            print(f"未知命令: {command}")
            print("可用命令: heart, star, smiley, rocket, tree, cat, rain, spinner, matrix, color")
    else:
        # 否则进入交互式菜单
        generator.interactive_menu()


if __name__ == "__main__":
    main()
