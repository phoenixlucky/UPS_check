#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UPS快递查询程序快速演示
"""

from ups_tracker import UPSTracker


def main():
    """快速演示程序功能"""
    print("🚀 UPS快递查询程序 - 快速演示")
    print("=" * 50)
    
    # 创建查询器
    tracker = UPSTracker()
    
    # 演示运单号验证
    print("\n📋 1. 运单号格式验证演示")
    test_numbers = [
        "1Z999AA12345678901",  # 标准格式
        "1Z 999 AA1 234 567 8901",  # 带空格
        "123456789012",  # 12位数字
        "INVALID123"  # 无效格式
    ]
    
    for number in test_numbers:
        is_valid = tracker.validate_tracking_number(number)
        status = "✅ 有效" if is_valid else "❌ 无效"
        print(f"  {number:<25} -> {status}")
    
    # 演示查询功能
    print("\n📋 2. 查询功能演示")
    demo_number = "1Z999AA12345678901"
    print(f"正在查询演示运单号: {demo_number}")
    
    result = tracker.track_package(demo_number)
    
    if result['success']:
        print("✅ 查询成功！")
        print(tracker.format_result(result))
    else:
        print(f"❌ 查询失败: {result['error']}")
        print("这是正常的，因为这是一个演示用的运单号。")
    
    print("\n📋 3. 使用说明")
    print("• 运行 'python ups_tracker.py' 进行交互式查询")
    print("• 运行 'python example.py' 查看详细使用示例")
    print("• 查看 README.md 了解完整文档")
    print("• 使用真实的UPS运单号可以获取实际的快递信息")
    
    print("\n✅ 演示完成！程序已准备就绪。")


if __name__ == "__main__":
    main()