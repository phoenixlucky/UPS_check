#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UPS快递查询程序
通过DrissionPage模拟浏览器访问UPS官网查询快递状态和详细信息
"""

import time
import re
from typing import Dict, List, Optional
from DrissionPage import ChromiumPage, ChromiumOptions
from DrissionPage.errors import ElementNotFoundError


class UPSTracker:
    """
    UPS快递查询类（基于DrissionPage网页自动化）
    """
    
    def __init__(self, headless=True, timeout=30):
        self.url = "https://www.ups.com/track?loc=en_US&requester=ST/track?loc=en_US"
        self.timeout = timeout
        self.page = None
        self.headless = headless
        
        # 元素定位器
        self.input_xpath = '//*[@id="stApp_trackingNumber"]'
        self.search_button_xpath = '//*[@id="stApp_btnTrack"]'
        self.result_xpath = '//*[@id="ups-main"]/div/app-root/div/app-track-details/div/div[1]/div/div/div/div/div[1]/div/div/div'
        
    def _setup_browser(self):
        """初始化浏览器"""
        try:
            # 配置浏览器选项
            options = ChromiumOptions()
            
            if self.headless:
                options.headless(True)
            
            # 基本配置
            options.set_argument('--no-sandbox')
            options.set_argument('--disable-dev-shm-usage')
            options.set_argument('--disable-gpu')
            options.set_argument('--window-size=1920,1080')
            options.set_user_agent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36')
            
            # 禁用图片加载提高速度
            options.set_pref('profile.managed_default_content_settings.images', 2)
            options.set_pref('profile.default_content_setting_values.notifications', 2)
            
            # 创建浏览器实例
            self.page = ChromiumPage(options)
            
            # 设置超时
            self.page.set.timeouts(self.timeout)
            
            print(f"✅ 浏览器初始化成功")
            return True
            
        except Exception as e:
            print(f"⚠️ 浏览器初始化失败: {str(e)}")
            return False
    
    def _close_browser(self):
        """关闭浏览器"""
        if self.page:
            try:
                self.page.quit()
            except:
                pass
            self.page = None
    
    def validate_tracking_number(self, tracking_number: str) -> bool:
        """验证UPS运单号格式"""
        if not tracking_number:
            return False
            
        # 移除空格和特殊字符
        clean_number = re.sub(r'[^A-Za-z0-9]', '', tracking_number.upper())
        
        # UPS运单号通常是以1Z开头的18位字符串
        if len(clean_number) == 18 and clean_number.startswith('1Z'):
            return True
        
        # 其他可能的UPS格式
        if len(clean_number) in [12, 25, 26, 34, 35] and clean_number.isalnum():
            return True
            
        return False
    
    def track_package(self, tracking_number: str) -> Dict:
        """
        查询UPS快递状态
        
        Args:
            tracking_number (str): UPS运单号
            
        Returns:
            Dict: 包含快递状态信息的字典
        """
        # 保存原始运单号
        original_number = tracking_number
        
        # 验证运单号格式
        if not self.validate_tracking_number(tracking_number):
            return {
                'success': False,
                'error': '无效的UPS运单号格式',
                'tracking_number': original_number
            }
        
        # 清理运单号
        clean_tracking_number = re.sub(r'[^A-Za-z0-9]', '', tracking_number.upper())
        
        # 初始化浏览器
        if not self._setup_browser():
            return {
                'success': False,
                'error': '浏览器初始化失败',
                'tracking_number': original_number
            }
        
        try:
            print(f"🌐 正在访问UPS官网...")
            
            # 访问UPS跟踪页面
            self.page.get(self.url)
            
            # 等待页面加载
            time.sleep(3)
            
            print(f"🔍 正在查找输入框...")
            
            # 查找输入框
            try:
                input_element = self.page.ele(self.input_xpath, timeout=10)
                if not input_element:
                    return {
                        'success': False,
                        'error': '未找到运单号输入框，页面可能已更新',
                        'tracking_number': original_number
                    }
            except ElementNotFoundError:
                return {
                    'success': False,
                    'error': '未找到运单号输入框，页面可能已更新',
                    'tracking_number': original_number
                }
            
            print(f"📝 正在输入运单号: {clean_tracking_number}")
            
            # 清空输入框并输入运单号
            input_element.clear()
            input_element.input(clean_tracking_number)
            
            # 等待输入完成
            time.sleep(1)
            
            print(f"🔍 正在点击搜索按钮...")
            
            # 查找并点击搜索按钮
            try:
                search_button = self.page.ele(self.search_button_xpath, timeout=5)
                if not search_button:
                    return {
                        'success': False,
                        'error': '未找到搜索按钮，页面可能已更新',
                        'tracking_number': original_number
                    }
                
                search_button.click()
            except ElementNotFoundError:
                return {
                    'success': False,
                    'error': '未找到搜索按钮，页面可能已更新',
                    'tracking_number': original_number
                }
            
            print(f"⏳ 等待查询结果...")
            
            # 等待结果页面加载
            time.sleep(5)
            
            # 查找结果区域
            try:
                result_element = self.page.ele(self.result_xpath, timeout=15)
                if not result_element:
                    # 检查是否有错误信息
                    error_elements = self.page.eles('xpath://div[contains(@class, "error") or contains(text(), "error") or contains(text(), "not found")]')
                    if error_elements:
                        error_text = error_elements[0].text
                        return {
                            'success': False,
                            'error': f'UPS查询错误: {error_text}',
                            'tracking_number': original_number
                        }
                    else:
                        return {
                            'success': False,
                            'error': '未找到查询结果，运单号可能不存在或页面结构已更新',
                            'tracking_number': original_number
                        }
            except ElementNotFoundError:
                return {
                    'success': False,
                    'error': '未找到查询结果区域，页面可能已更新',
                    'tracking_number': original_number
                }
            
            print(f"📊 正在解析查询结果...")
            
            # 解析查询结果
            return self._parse_result_page(original_number)
            
        except Exception as timeout_e:
            if "timeout" in str(timeout_e).lower():
                return {
                    'success': False,
                    'error': '页面加载超时，请检查网络连接或稍后重试',
                    'tracking_number': original_number
                }
            else:
                raise timeout_e
        except Exception as e:
            return {
                'success': False,
                'error': f'查询过程中发生错误: {str(e)}',
                'tracking_number': original_number
            }
        finally:
            # 关闭浏览器
            self._close_browser()
    
    def _parse_result_page(self, tracking_number: str) -> Dict:
        """解析结果页面"""
        try:
            result = {
                'success': True,
                'tracking_number': tracking_number,
                'shipment_info': {},
                'current_status': {},
                'tracking_history': [],
                'delivery_info': {},
                'raw_html': ''
            }
            
            # 获取页面HTML以便调试
            result['raw_html'] = self.page.html[:1000]  # 只保存前1000字符
            
            # 尝试提取当前状态
            status_elements = self.page.eles('xpath://div[contains(@class, "status") or contains(@class, "current")]')
            if status_elements:
                status_text = ""
                for element in status_elements[:3]:  # 只取前3个相关元素
                    text = element.text.strip()
                    if text and len(text) < 200:  # 避免获取过长的文本
                        status_text += text + " "
                
                result['current_status'] = {
                    'status_description': status_text.strip(),
                    'location': '',
                    'date': '',
                    'time': ''
                }
            
            # 尝试提取跟踪历史
            history_elements = self.page.eles('xpath://div[contains(@class, "activity") or contains(@class, "history") or contains(@class, "timeline")]')
            for i, element in enumerate(history_elements[:10]):  # 最多取10条记录
                text = element.text.strip()
                if text and len(text) < 500:  # 避免过长的文本
                    result['tracking_history'].append({
                        'date': '',
                        'time': '',
                        'description': text,
                        'location': ''
                    })
            
            # 尝试提取快递基本信息
            info_elements = self.page.eles('xpath://div[contains(@class, "shipment") or contains(@class, "package")]')
            if info_elements:
                info_text = ""
                for element in info_elements[:3]:
                    text = element.text.strip()
                    if text and len(text) < 200:
                        info_text += text + " "
                
                result['shipment_info'] = {
                    'service_type': '',
                    'package_count': '',
                    'weight': '',
                    'shipper': '',
                    'consignee': '',
                    'description': info_text.strip()
                }
            
            # 如果没有找到任何有用的信息，提取页面主要文本
            if not result['current_status'] and not result['tracking_history']:
                main_content = self.page.ele('xpath://main') or self.page.ele('xpath://body')
                if main_content:
                    content_text = main_content.text[:2000]  # 获取前2000字符
                    result['page_content'] = content_text
                    
                    # 简单的文本分析
                    if 'delivered' in content_text.lower():
                        result['current_status']['status_description'] = '已配送'
                    elif 'in transit' in content_text.lower():
                        result['current_status']['status_description'] = '运输中'
                    elif 'out for delivery' in content_text.lower():
                        result['current_status']['status_description'] = '派送中'
                    else:
                        result['current_status']['status_description'] = '状态未知'
            
            return result
            
        except Exception as e:
            return {
                'success': False,
                'error': f'解析结果页面失败: {str(e)}',
                'tracking_number': tracking_number
            }
    
    def format_result(self, result: Dict) -> str:
        """格式化查询结果为可读字符串"""
        if not result['success']:
            return f"❌ 查询失败: {result['error']}"
        
        output = []
        output.append(f"📦 UPS快递查询结果")
        output.append(f"运单号: {result['tracking_number']}")
        output.append("-" * 50)
        
        # 当前状态
        if result.get('current_status'):
            status = result['current_status']
            output.append("🚚 当前状态:")
            if status.get('status_description'):
                output.append(f"  状态: {status['status_description']}")
            if status.get('location'):
                output.append(f"  位置: {status['location']}")
            if status.get('date') and status.get('time'):
                output.append(f"  时间: {status['date']} {status['time']}")
            output.append("")
        
        # 快递基本信息
        if result.get('shipment_info'):
            info = result['shipment_info']
            output.append("📋 快递信息:")
            if info.get('service_type'):
                output.append(f"  服务类型: {info['service_type']}")
            if info.get('description'):
                output.append(f"  描述: {info['description']}")
            output.append("")
        
        # 跟踪历史
        if result.get('tracking_history'):
            output.append("📜 跟踪历史:")
            for i, activity in enumerate(result['tracking_history'][:5]):  # 只显示最近5条
                output.append(f"  {i+1}. {activity.get('description', '')}")
                if activity.get('location'):
                    output.append(f"     位置: {activity['location']}")
                output.append("")
        
        # 页面内容（调试用）
        if result.get('page_content') and len(result['page_content']) > 10:
            output.append("📄 页面主要内容:")
            content = result['page_content'][:500]  # 只显示前500字符
            output.append(f"  {content}...")
            output.append("")
        
        return "\n".join(output)


def main():
    """主函数"""
    print("🚀 UPS快递查询工具 (DrissionPage版)")
    print("=" * 50)
    
    tracker = UPSTracker(headless=False)  # 设置为False以便调试时看到浏览器
    
    while True:
        tracking_number = input("\n请输入UPS运单号 (输入 'quit' 退出): ").strip()
        
        if tracking_number.lower() in ['quit', 'exit', 'q']:
            print("👋 再见！")
            break
        
        if not tracking_number:
            print("❌ 请输入有效的运单号")
            continue
        
        print(f"\n🔍 正在查询运单号: {tracking_number}")
        print("请稍候...")
        
        result = tracker.track_package(tracking_number)
        print("\n" + tracker.format_result(result))
        
        # 询问是否继续
        continue_query = input("\n是否继续查询其他快递? (y/n): ").strip().lower()
        if continue_query not in ['y', 'yes', '是']:
            print("👋 再见！")
            break


if __name__ == "__main__":
    main()