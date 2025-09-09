#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UPS快递查询程序测试（DrissionPage版本）
"""

from ups_tracker import UPSTracker


def test_validation():
    """测试运单号验证功能"""
    print("🧪 测试运单号格式验证:")
    
    tracker = UPSTracker()
    
    test_cases = [
        ("1ZF21B300302267491", True, "您提供的真实运单号"),
        ("1Z999AA12345678901", True, "标准18位格式"),
        ("123456789012", True, "12位数字格式"),
        ("INVALID123", False, "无效格式"),
    ]
    
    all_passed = True
    for tracking_number, expected, description in test_cases:
        result = tracker.validate_tracking_number(tracking_number)
        status = "✅" if result == expected else "❌"
        print(f"  {status} {description}: '{tracking_number}' -> {result}")
        if result != expected:
            all_passed = False
    
    return all_passed


def test_query():
    """测试查询功能"""
    print("\n🧪 测试查询功能:")
    
    # 使用您提供的真实运单号进行测试
    tracking_number = "1ZF21B300302267491"
    
    print(f"正在查询真实运单号: {tracking_number}")
    print("注意: 这将打开浏览器进行实际查询")
    
    tracker = UPSTracker(headless=False)  # 不使用无头模式，方便观察
    
    result = tracker.track_package(tracking_number)
    
    if result['success']:
        print("✅ 查询成功！")
        print(tracker.format_result(result))
        return True
    else:
        print(f"❌ 查询失败: {result['error']}")
        return False


def main():
    """主测试函数"""
    print("🚀 UPS快递查询程序测试 (DrissionPage版)")
    print("=" * 60)
    
    # 测试验证功能
    validation_passed = test_validation()
    
    # 询问是否进行实际查询测试
    test_query_confirm = input("\n是否进行实际查询测试？这将打开浏览器访问UPS网站 (y/n): ").strip().lower()
    
    query_passed = True
    if test_query_confirm in ['y', 'yes', '是']:
        query_passed = test_query()
    else:
        print("跳过查询测试")
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试结果汇总:")
    print(f"运单号验证: {'✅ 通过' if validation_passed else '❌ 失败'}")
    print(f"查询功能: {'✅ 通过' if query_passed else '❌ 失败'}")
    
    if validation_passed and query_passed:
        print("\n🎉 所有测试通过！程序已准备就绪。")
        print("\n📋 使用说明:")
        print("1. 运行 'python ups_tracker.py' 开始查询")
        print("2. 程序将自动打开浏览器进行查询")
        print("3. 输入真实的UPS运单号获取详细信息")
    else:
        print("\n⚠️ 部分测试失败，请检查程序配置。")


if __name__ == "__main__":
    main()