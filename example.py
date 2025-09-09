#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UPS快递查询程序使用示例
"""

from ups_tracker import UPSTracker
import json


def example_single_query():
    """单个运单号查询示例"""
    print("=" * 60)
    print("📦 UPS快递查询示例 - 单个查询")
    print("=" * 60)
    
    # 创建UPS查询器实例
    tracker = UPSTracker()
    
    # 示例运单号（请替换为真实的运单号）
    tracking_number = "1Z999AA1234567890"
    
    print(f"正在查询运单号: {tracking_number}")
    
    # 执行查询
    result = tracker.track_package(tracking_number)
    
    # 显示格式化结果
    print(tracker.format_result(result))
    
    # 显示原始JSON数据（可选）
    if result['success'] and 'raw_data' in result:
        print("\n" + "=" * 60)
        print("📋 原始JSON数据:")
        print("=" * 60)
        print(json.dumps(result['raw_data'], indent=2, ensure_ascii=False))


def example_batch_query():
    """批量查询示例"""
    print("\n" + "=" * 60)
    print("📦 UPS快递查询示例 - 批量查询")
    print("=" * 60)
    
    # 创建UPS查询器实例
    tracker = UPSTracker()
    
    # 示例运单号列表（请替换为真实的运单号）
    tracking_numbers = [
        "1Z999AA1234567890",
        "1Z999AA0987654321",
        "1Z999AA1111111111"
    ]
    
    for i, tracking_number in enumerate(tracking_numbers, 1):
        print(f"\n📋 查询 {i}/{len(tracking_numbers)}: {tracking_number}")
        print("-" * 40)
        
        result = tracker.track_package(tracking_number)
        
        if result['success']:
            # 只显示关键信息
            if 'current_status' in result and result['current_status']:
                status = result['current_status']['status_description']
                location = result['current_status'].get('location', '未知位置')
                print(f"✅ 状态: {status}")
                print(f"📍 位置: {location}")
            else:
                print("✅ 查询成功，但状态信息不完整")
        else:
            print(f"❌ 查询失败: {result['error']}")


def example_with_validation():
    """带运单号验证的查询示例"""
    print("\n" + "=" * 60)
    print("📦 UPS快递查询示例 - 运单号验证")
    print("=" * 60)
    
    tracker = UPSTracker()
    
    # 测试不同格式的运单号
    test_numbers = [
        "1Z999AA1234567890",  # 标准UPS格式
        "123456789012",       # 12位数字
        "INVALID123",         # 无效格式
        "",                   # 空字符串
        "1Z 999 AA1 234 567 890"  # 带空格的格式
    ]
    
    for tracking_number in test_numbers:
        print(f"\n🔍 测试运单号: '{tracking_number}'")
        
        # 验证格式
        is_valid = tracker.validate_tracking_number(tracking_number)
        print(f"格式验证: {'✅ 有效' if is_valid else '❌ 无效'}")
        
        if is_valid:
            # 如果格式有效，执行查询
            result = tracker.track_package(tracking_number)
            print(f"查询结果: {'✅ 成功' if result['success'] else '❌ 失败'}")
            if not result['success']:
                print(f"失败原因: {result['error']}")


def example_custom_formatting():
    """自定义结果格式化示例"""
    print("\n" + "=" * 60)
    print("📦 UPS快递查询示例 - 自定义格式化")
    print("=" * 60)
    
    tracker = UPSTracker()
    tracking_number = "1Z999AA1234567890"
    
    result = tracker.track_package(tracking_number)
    
    if result['success']:
        # 自定义简洁格式
        print("📋 简洁格式:")
        print(f"运单号: {result['tracking_number']}")
        if 'current_status' in result and result['current_status']:
            print(f"状态: {result['current_status'].get('status_description', '未知')}")
        
        # 自定义详细格式
        print("\n📋 详细格式:")
        print(tracker.format_result(result))
        
        # 自定义JSON格式
        print("\n📋 JSON格式:")
        clean_result = {k: v for k, v in result.items() if k != 'raw_data'}
        print(json.dumps(clean_result, indent=2, ensure_ascii=False))
    else:
        print(f"查询失败: {result['error']}")


def interactive_demo():
    """交互式演示"""
    print("\n" + "=" * 60)
    print("📦 UPS快递查询 - 交互式演示")
    print("=" * 60)
    print("提示: 输入真实的UPS运单号进行测试")
    print("示例格式: 1Z999AA1234567890")
    print("输入 'demo' 使用演示数据")
    print("输入 'quit' 退出")
    
    tracker = UPSTracker()
    
    while True:
        tracking_number = input("\n请输入运单号: ").strip()
        
        if tracking_number.lower() == 'quit':
            break
        elif tracking_number.lower() == 'demo':
            tracking_number = "1Z999AA1234567890"
            print(f"使用演示运单号: {tracking_number}")
        
        if not tracking_number:
            print("❌ 请输入有效的运单号")
            continue
        
        print("\n🔍 查询中...")
        result = tracker.track_package(tracking_number)
        print(tracker.format_result(result))


def main():
    """主函数 - 运行所有示例"""
    print("🚀 UPS快递查询程序示例集合")
    print("本示例展示了如何使用UPS查询程序的各种功能")
    
    try:
        # 运行各种示例
        example_single_query()
        example_batch_query()
        example_with_validation()
        example_custom_formatting()
        
        # 交互式演示
        run_interactive = input("\n是否运行交互式演示? (y/n): ").strip().lower()
        if run_interactive in ['y', 'yes', '是']:
            interactive_demo()
        
        print("\n✅ 示例演示完成！")
        
    except KeyboardInterrupt:
        print("\n\n👋 用户中断，程序退出")
    except Exception as e:
        print(f"\n❌ 程序出错: {str(e)}")


if __name__ == "__main__":
    main()