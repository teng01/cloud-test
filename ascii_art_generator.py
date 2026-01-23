#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ASCII 艺术生成器 - 一个有趣的小工具
可以生成各种有趣的 ASCII 艺术图案和动画效果
"""

import time
import random
import sys
from typing import Dict, List, Optional


class ANSIColors:
    """ANSI 颜色代码常量"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    
    # 光标控制
    CURSOR_UP_15 = '\033[15A'
    CURSOR_DOWN_15 = '\033[15B'


class ASCIIArtGenerator:
    """ASCII 艺术生成器主类"""
    
    # 动画参数常量
    RAIN_DURATION_MULTIPLIER = 10
    RAIN_LINE_COUNT = 10
    RAIN_CHARS_PER_LINE = 30
    RAIN_SLEEP_TIME = 0.1
    
    MATRIX_DURATION_MULTIPLIER = 10
    MATRIX_LINE_COUNT = 15
    MATRIX_CHARS_PER_LINE = 50
    MATRIX_SLEEP_TIME = 0.05
    
    SPINNER_SLEEP_TIME = 0.1
    
    def __init__(self):
        """初始化生成器，加载所有图案"""
        self.patterns = self._load_patterns()
        self.command_handlers = self._init_command_handlers()
        self.menu_options = self._init_menu_options()
    
    def _load_patterns(self) -> Dict[str, List[str]]:
        """加载所有 ASCII 图案"""
        return {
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
    
    def _init_command_handlers(self) -> Dict[str, callable]:
        """初始化命令行处理器映射"""
        return {
            'heart': lambda: self.print_pattern('heart'),
            'star': lambda: self.print_pattern('star'),
            'smiley': lambda: self.print_pattern('smiley'),
            'rocket': lambda: self.print_pattern('rocket'),
            'tree': lambda: self.print_pattern('tree'),
            'cat': lambda: self.print_pattern('cat'),
            'rain': lambda: self.animate_rain(5),
            'spinner': lambda: self.animate_spinner("加载中", 3),
            'matrix': lambda: self.matrix_effect(5),
            'color': self._handle_color_command
        }
    
    def _init_menu_options(self) -> List[Dict[str, any]]:
        """初始化菜单选项配置"""
        return [
            {'key': '1', 'label': '显示心形图案 ❤️', 'action': lambda: self.print_pattern('heart')},
            {'key': '2', 'label': '显示星星图案 ⭐', 'action': lambda: self.print_pattern('star')},
            {'key': '3', 'label': '显示笑脸图案 😊', 'action': lambda: self.print_pattern('smiley')},
            {'key': '4', 'label': '显示火箭图案 🚀', 'action': lambda: self.print_pattern('rocket')},
            {'key': '5', 'label': '显示树形图案 🌲', 'action': lambda: self.print_pattern('tree')},
            {'key': '6', 'label': '显示猫咪图案 🐱', 'action': lambda: self.print_pattern('cat')},
            {'key': '7', 'label': '下雨动画 🌧️', 'action': lambda: self.animate_rain(3)},
            {'key': '8', 'label': '旋转加载动画 ⏳', 'action': lambda: self.animate_spinner("正在处理", 2)},
            {'key': '9', 'label': '彩色文字效果 🌈', 'action': self._handle_colorful_text_input},
            {'key': '10', 'label': '矩阵效果 💚', 'action': lambda: self.matrix_effect(3)},
            {'key': '11', 'label': '随机图案 🎲', 'action': self._handle_random_pattern},
        ]
    
    def _handle_color_command(self):
        """处理颜色命令"""
        text = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "Hello World!"
        self.print_colorful_text(text)
    
    def _handle_colorful_text_input(self):
        """处理交互式彩色文字输入"""
        text = input("请输入要显示的文本: ")
        self.print_colorful_text(text)
    
    def _handle_random_pattern(self):
        """处理随机图案显示"""
        pattern = random.choice(list(self.patterns.keys()))
        print(f"\n随机图案: {pattern}")
        self.print_pattern(pattern)
    
    def print_pattern(self, pattern_name: str) -> None:
        """打印指定的图案"""
        if pattern_name in self.patterns:
            print("\n".join(self.patterns[pattern_name]))
        else:
            print(f"未知图案: {pattern_name}")
            print(f"可用图案: {', '.join(self.patterns.keys())}")
    
    def animate_rain(self, duration: int = 5) -> None:
        """下雨动画效果"""
        print("\n开始下雨动画... (按 Ctrl+C 停止)")
        chars = "|/\\"
        try:
            for _ in range(duration * self.RAIN_DURATION_MULTIPLIER):
                for _ in range(self.RAIN_LINE_COUNT):
                    line = "".join([random.choice(chars) + " " 
                                   for _ in range(self.RAIN_CHARS_PER_LINE)])
                    print(line, end='\r')
                    time.sleep(self.RAIN_SLEEP_TIME)
                print()
        except KeyboardInterrupt:
            print("\n动画已停止")
    
    def animate_spinner(self, message: str = "加载中", duration: int = 3) -> None:
        """旋转加载动画"""
        spinner_chars = "|/-\\"
        print(f"\n{message}", end="", flush=True)
        start_time = time.time()
        i = 0
        try:
            while time.time() - start_time < duration:
                char = spinner_chars[i % len(spinner_chars)]
                print(f"\r{message} {char}", end="", flush=True)
                i += 1
                time.sleep(self.SPINNER_SLEEP_TIME)
            print(f"\r{message} ✓ 完成!")
        except KeyboardInterrupt:
            print("\n已取消")
    
    def print_colorful_text(self, text: str) -> None:
        """打印彩色文本（使用 ANSI 颜色代码）"""
        colors = {
            'red': ANSIColors.RED,
            'green': ANSIColors.GREEN,
            'yellow': ANSIColors.YELLOW,
            'blue': ANSIColors.BLUE,
            'magenta': ANSIColors.MAGENTA,
            'cyan': ANSIColors.CYAN,
            'reset': ANSIColors.RESET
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
    
    def matrix_effect(self, duration: int = 5) -> None:
        """矩阵雨效果（简化版）"""
        print("\n矩阵效果启动... (按 Ctrl+C 停止)")
        chars = "01"
        try:
            for _ in range(duration * self.MATRIX_DURATION_MULTIPLIER):
                for _ in range(self.MATRIX_LINE_COUNT):
                    line = "".join([random.choice(chars) 
                                   for _ in range(self.MATRIX_CHARS_PER_LINE)])
                    print(f"{ANSIColors.GREEN}{line}{ANSIColors.RESET}")
                    time.sleep(self.MATRIX_SLEEP_TIME)
                print(ANSIColors.CURSOR_UP_15, end="")
        except KeyboardInterrupt:
            print("\n效果已停止")
            print(ANSIColors.CURSOR_DOWN_15, end="")
    
    def print_banner(self) -> None:
        """打印欢迎横幅"""
        banner = """
╔═══════════════════════════════════════╗
║   🎨 ASCII 艺术生成器 🎨              ║
║   有趣的小工具集合                     ║
╚═══════════════════════════════════════╝
        """
        print(banner)
    
    def interactive_menu(self) -> None:
        """交互式菜单"""
        self.print_banner()
        while True:
            print("\n" + "="*40)
            print("请选择功能:")
            for option in self.menu_options:
                print(f"{option['key']}. {option['label']}")
            print("0. 退出")
            print("="*40)
            
            choice = input("\n请输入选项: ").strip()
            
            if choice == '0':
                print("\n感谢使用！再见！👋")
                break
            
            # 查找并执行对应的操作
            option = next((opt for opt in self.menu_options if opt['key'] == choice), None)
            if option:
                option['action']()
            else:
                print("无效选项，请重试！")
    
    def handle_command(self, command: str) -> bool:
        """处理命令行命令，返回是否成功执行"""
        handler = self.command_handlers.get(command)
        if handler:
            handler()
            return True
        return False
    
    def get_available_commands(self) -> List[str]:
        """获取所有可用的命令列表"""
        return list(self.command_handlers.keys())


def main():
    """主函数"""
    generator = ASCIIArtGenerator()
    
    # 如果提供了命令行参数，直接执行
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if not generator.handle_command(command):
            print(f"未知命令: {command}")
            commands = ", ".join(generator.get_available_commands())
            print(f"可用命令: {commands}")
    else:
        # 否则进入交互式菜单
        generator.interactive_menu()


if __name__ == "__main__":
    main()
