#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
有趣的事实生成器 - 随机展示一些有趣的知识
"""

import random
import time
import sys
from typing import List, Callable, Dict
from utils import TerminalUtils, InputValidator


class ContentData:
    """内容数据类，存储所有文本内容"""
    
    FUN_FACTS = [
        "🐧 企鹅可以跳得比人类还高！",
        "🐝 蜜蜂的翅膀每秒可以扇动200次！",
        "🌊 海洋覆盖了地球表面的71%！",
        "⚡ 闪电的温度比太阳表面还要热！",
        "🐌 蜗牛可以睡3年！",
        "🦈 鲨鱼已经存在了4亿年！",
        "🌍 地球每天有大约1000次地震！",
        "🍌 香蕉是浆果，但草莓不是！",
        "🐙 章鱼有三个心脏！",
        "🌙 月球正在以每年3.8厘米的速度远离地球！",
        "🐬 海豚有名字，它们用独特的口哨声来识别彼此！",
        "🍯 蜂蜜永远不会变质！",
        "🦎 变色龙可以同时看两个不同的方向！",
        "🐘 大象是唯一不会跳的哺乳动物！",
        "🌵 仙人掌可以在没有水的情况下存活数年！",
        "🦋 蝴蝶用脚来品尝食物！",
        "🐸 青蛙可以透过皮肤喝水！",
        "🌲 一棵树每年可以产生约118公斤的氧气！",
        "🦅 鹰可以从3公里外看到一只兔子！",
        "🐨 考拉每天睡18-22小时！",
        "🦜 鹦鹉可以活到80岁！",
        "🐳 蓝鲸的心脏和一辆小汽车一样大！",
        "🌻 向日葵总是面向太阳！",
        "🦉 猫头鹰可以转动头部270度！"
    ]
    
    JOKES = [
        "为什么程序员喜欢黑暗模式？\n因为光明中有bug！🐛",
        "为什么电脑永远不会感冒？\n因为它有Windows（窗户）！🪟",
        "为什么数学书总是很悲伤？\n因为它有太多问题！📚",
        "为什么程序员分不清万圣节和圣诞节？\n因为 Oct 31 == Dec 25！🎃🎄",
        "为什么Python程序员不喜欢自然？\n因为他们习惯用import！🐍",
        "为什么数据库总是很累？\n因为它一直在做查询！💾",
        "为什么JavaScript开发者总是很乐观？\n因为他们知道undefined不是错误！😄",
        "为什么程序员喜欢用命令行？\n因为GUI太图形化了！⌨️",
        "为什么Git总是很忙？\n因为它一直在提交！💻",
        "为什么程序员不喜欢自然数？\n因为他们从0开始计数！🔢"
    ]
    
    QUOTES = [
        "代码就像幽默，当你必须解释它时，它就不那么好了。",
        "编程不是关于你知道什么，而是关于你能解决什么问题。",
        "最好的代码是没有代码。",
        "过早优化是万恶之源。",
        "任何傻瓜都能写出计算机能理解的代码。好的程序员能写出人能读懂的代码。"
    ]


class DisplayFormatter:
    """显示格式化工具类"""
    
    SEPARATOR_LENGTH = 50
    ANIMATION_DELAY = 0.02
    
    @staticmethod
    def print_with_animation(text: str, delay: float = None) -> None:
        """逐字符打印，产生打字机效果"""
        if delay is None:
            delay = DisplayFormatter.ANIMATION_DELAY
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    
    @staticmethod
    def format_content(title: str, content: str, use_animation: bool = True) -> None:
        """格式化并显示内容"""
        print()
        TerminalUtils.print_separator("=", DisplayFormatter.SEPARATOR_LENGTH, "cyan")
        TerminalUtils.print_colored(f"{title}:", "yellow", bold=True)
        TerminalUtils.print_separator("=", DisplayFormatter.SEPARATOR_LENGTH, "cyan")
        if use_animation:
            DisplayFormatter.print_with_animation(content)
        else:
            print(content)
        TerminalUtils.print_separator("=", DisplayFormatter.SEPARATOR_LENGTH, "cyan")


class FunFactsGenerator:
    """有趣事实生成器主类"""
    
    def __init__(self):
        """初始化生成器"""
        self.data = ContentData()
        self.command_handlers = self._init_command_handlers()
        self.menu_options = self._init_menu_options()
    
    def _init_command_handlers(self) -> Dict[str, Callable]:
        """初始化命令行处理器映射"""
        return {
            'fact': self.show_fun_fact,
            'f': self.show_fun_fact,
            'joke': self.tell_joke,
            'j': self.tell_joke,
            'quote': self.show_quote,
            'q': self.show_quote,
        }
    
    def _init_menu_options(self) -> List[Dict[str, any]]:
        """初始化菜单选项配置"""
        return [
            {'key': '1', 'label': '📚 显示有趣的事实', 'action': self.show_fun_fact},
            {'key': '2', 'label': '😄 讲个笑话', 'action': self.tell_joke},
            {'key': '3', 'label': '💭 显示编程名言', 'action': self.show_quote},
            {'key': '4', 'label': '🎲 随机内容', 'action': self.show_random_content},
        ]
    
    def show_fun_fact(self) -> None:
        """显示一个随机有趣的事实"""
        fact = random.choice(self.data.FUN_FACTS)
        DisplayFormatter.format_content("📚 有趣的事实", fact)
    
    def tell_joke(self) -> None:
        """讲一个随机笑话"""
        joke = random.choice(self.data.JOKES)
        DisplayFormatter.format_content("😄 笑话时间", joke)
    
    def show_quote(self) -> None:
        """显示一个随机名言"""
        quote = random.choice(self.data.QUOTES)
        DisplayFormatter.format_content("💭 编程名言", f'"{quote}"')
    
    def show_random_content(self) -> None:
        """显示随机内容"""
        options = [self.show_fun_fact, self.tell_joke, self.show_quote]
        random.choice(options)()
    
    def print_banner(self) -> None:
        """打印欢迎横幅"""
        print()
        TerminalUtils.print_banner("🎲 有趣的事实生成器 🎲", width=50)
        print()
    
    def interactive_mode(self) -> None:
        """交互模式"""
        self.print_banner()
        while True:
            print()
            TerminalUtils.print_separator("-", DisplayFormatter.SEPARATOR_LENGTH, "cyan")
            TerminalUtils.print_colored("请选择:", "yellow", bold=True)
            for option in self.menu_options:
                print(f"  {option['key']}. {option['label']}")
            TerminalUtils.print_colored("  0. 退出", "red")
            TerminalUtils.print_separator("-", DisplayFormatter.SEPARATOR_LENGTH, "cyan")
            
            choice = TerminalUtils.safe_input("\n请输入选项 (0-4): ").strip()
            
            if choice == '0':
                print()
                TerminalUtils.print_colored("感谢使用！祝你今天过得愉快！🌟", "green", bold=True)
                print()
                break
            
            # 查找并执行对应的操作
            option = next((opt for opt in self.menu_options if opt['key'] == choice), None)
            if option:
                option['action']()
            else:
                TerminalUtils.print_colored("无效选项，请重试！", "red")
    
    def handle_command(self, command: str) -> bool:
        """处理命令行命令，返回是否成功执行"""
        handler = self.command_handlers.get(command.lower())
        if handler:
            handler()
            return True
        return False
    
    def get_usage_info(self) -> str:
        """获取使用说明"""
        return "用法: python fun_facts.py [fact|joke|quote]\n或者直接运行进入交互模式"


def main():
    """主函数"""
    generator = FunFactsGenerator()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if not generator.handle_command(command):
            print(generator.get_usage_info())
    else:
        generator.interactive_mode()


if __name__ == "__main__":
    main()
