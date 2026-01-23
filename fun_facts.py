#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
有趣的事实生成器 - 随机展示一些有趣的知识
"""

import random
import time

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


def print_with_animation(text, delay=0.03):
    """逐字符打印，产生打字机效果"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def show_fun_fact():
    """显示一个随机有趣的事实"""
    fact = random.choice(FUN_FACTS)
    print("\n" + "="*50)
    print("📚 有趣的事实:")
    print("="*50)
    print_with_animation(fact, 0.02)
    print("="*50)


def tell_joke():
    """讲一个随机笑话"""
    joke = random.choice(JOKES)
    print("\n" + "="*50)
    print("😄 笑话时间:")
    print("="*50)
    print_with_animation(joke, 0.02)
    print("="*50)


def show_quote():
    """显示一个随机名言"""
    quote = random.choice(QUOTES)
    print("\n" + "="*50)
    print("💭 编程名言:")
    print("="*50)
    print_with_animation(f'"{quote}"', 0.02)
    print("="*50)


def interactive_mode():
    """交互模式"""
    print("\n" + "╔" + "═"*48 + "╗")
    print("║" + " "*10 + "🎲 有趣的事实生成器 🎲" + " "*10 + "║")
    print("╚" + "═"*48 + "╝")
    
    while True:
        print("\n" + "-"*50)
        print("请选择:")
        print("1. 📚 显示有趣的事实")
        print("2. 😄 讲个笑话")
        print("3. 💭 显示编程名言")
        print("4. 🎲 随机内容")
        print("0. 退出")
        print("-"*50)
        
        choice = input("\n请输入选项 (0-4): ").strip()
        
        if choice == '0':
            print("\n感谢使用！祝你今天过得愉快！🌟")
            break
        elif choice == '1':
            show_fun_fact()
        elif choice == '2':
            tell_joke()
        elif choice == '3':
            show_quote()
        elif choice == '4':
            options = [show_fun_fact, tell_joke, show_quote]
            random.choice(options)()
        else:
            print("无效选项，请重试！")


def main():
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        if command in ['fact', 'f']:
            show_fun_fact()
        elif command in ['joke', 'j']:
            tell_joke()
        elif command in ['quote', 'q']:
            show_quote()
        else:
            print("用法: python fun_facts.py [fact|joke|quote]")
            print("或者直接运行进入交互模式")
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
