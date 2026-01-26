#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通用工具模块 - 提供共享的实用功能
"""

import os
import sys
from typing import Optional


class ANSIColors:
    """ANSI 颜色代码常量"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'
    
    # 光标控制
    CURSOR_UP_15 = '\033[15A'
    CURSOR_DOWN_15 = '\033[15B'
    CLEAR_LINE = '\033[2K'
    CLEAR_SCREEN = '\033[2J'
    CURSOR_HOME = '\033[H'


class TerminalUtils:
    """终端工具类"""
    
    @staticmethod
    def clear_screen() -> None:
        """清屏"""
        os.system('cls' if os.name == 'nt' else 'clear')
        # 或者使用 ANSI 代码（更通用）
        # print(ANSIColors.CLEAR_SCREEN + ANSIColors.CURSOR_HOME, end='')
    
    @staticmethod
    def print_colored(text: str, color: str = 'white', bold: bool = False, end: str = '\n') -> None:
        """打印彩色文本"""
        color_map = {
            'red': ANSIColors.RED,
            'green': ANSIColors.GREEN,
            'yellow': ANSIColors.YELLOW,
            'blue': ANSIColors.BLUE,
            'magenta': ANSIColors.MAGENTA,
            'cyan': ANSIColors.CYAN,
            'white': ANSIColors.WHITE,
        }
        
        color_code = color_map.get(color.lower(), ANSIColors.WHITE)
        bold_code = ANSIColors.BOLD if bold else ''
        reset_code = ANSIColors.RESET
        
        print(f"{bold_code}{color_code}{text}{reset_code}", end=end)
    
    @staticmethod
    def print_separator(char: str = "=", length: int = 50, color: Optional[str] = None) -> None:
        """打印分隔线"""
        line = char * length
        if color:
            TerminalUtils.print_colored(line, color)
        else:
            print(line)
    
    @staticmethod
    def print_banner(text: str, width: int = 50, border_char: str = "═") -> None:
        """打印横幅"""
        padding = (width - len(text) - 2) // 2
        print("╔" + border_char * (width - 2) + "╗")
        print("║" + " " * padding + text + " " * (width - 2 - padding - len(text)) + "║")
        print("╚" + border_char * (width - 2) + "╝")
    
    @staticmethod
    def get_terminal_width() -> int:
        """获取终端宽度"""
        try:
            return os.get_terminal_size().columns
        except (OSError, AttributeError):
            return 80  # 默认宽度
    
    @staticmethod
    def center_text(text: str, width: Optional[int] = None) -> str:
        """居中文本"""
        if width is None:
            width = TerminalUtils.get_terminal_width()
        return text.center(width)
    
    @staticmethod
    def safe_input(prompt: str, default: Optional[str] = None) -> str:
        """安全的输入函数，支持默认值"""
        try:
            user_input = input(prompt).strip()
            return user_input if user_input else (default or "")
        except (EOFError, KeyboardInterrupt):
            print("\n\n操作已取消")
            sys.exit(0)


class InputValidator:
    """输入验证工具类"""
    
    @staticmethod
    def validate_choice(choice: str, valid_options: list, case_sensitive: bool = False) -> bool:
        """验证选择是否有效"""
        if not case_sensitive:
            choice = choice.lower()
            valid_options = [opt.lower() if isinstance(opt, str) else opt for opt in valid_options]
        return choice in valid_options
    
    @staticmethod
    def validate_int(value: str, min_val: Optional[int] = None, max_val: Optional[int] = None) -> Optional[int]:
        """验证并转换整数"""
        try:
            num = int(value)
            if min_val is not None and num < min_val:
                return None
            if max_val is not None and num > max_val:
                return None
            return num
        except ValueError:
            return None
    
    @staticmethod
    def get_valid_input(prompt: str, validator: callable, error_msg: str = "输入无效，请重试") -> any:
        """获取有效输入"""
        while True:
            value = TerminalUtils.safe_input(prompt)
            result = validator(value)
            if result is not None:
                return result
            print(error_msg)
