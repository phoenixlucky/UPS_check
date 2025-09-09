# UPS快递查询程序

一个用于查询UPS快递状态和详细信息的Python程序，通过UPS官网API获取实时的快递跟踪数据。

## 🚀 功能特性

- ✅ **实时查询**: 通过UPS官网API获取最新的快递状态
- ✅ **详细信息**: 包含快递状态、位置、时间、配送信息等完整数据
- ✅ **格式验证**: 自动验证UPS运单号格式的有效性
- ✅ **友好显示**: 提供格式化的中文显示结果
- ✅ **批量查询**: 支持同时查询多个运单号
- ✅ **错误处理**: 完善的异常处理和错误提示
- ✅ **交互模式**: 支持命令行交互式查询

## 📋 支持的运单号格式

- **标准UPS格式**: 1Z开头的18位字符串 (如: 1Z999AA1234567890)
- **其他格式**: 12位、25位、26位、34位、35位的字母数字组合

## 🛠️ 安装说明

### 1. 克隆或下载项目
```bash
git clone <项目地址>
cd UPS_check
```

### 2. 安装Python依赖
```bash
pip install -r requirements.txt
```

### 3. 验证安装
```bash
python ups_tracker.py
```

## 💻 使用方法

### 方法一：交互式使用
```bash
python ups_tracker.py
```
然后按照提示输入UPS运单号即可。

### 方法二：作为模块使用
```python
from ups_tracker import UPSTracker

# 创建查询器实例
tracker = UPSTracker()

# 查询单个运单号
result = tracker.track_package("1Z999AA1234567890")

# 显示结果
print(tracker.format_result(result))
```

### 方法三：运行示例程序
```bash
python example.py
```

## 📊 返回数据结构

查询成功时返回的数据结构：

```python
{
    'success': True,
    'tracking_number': '运单号',
    'shipment_info': {
        'service_type': '服务类型',
        'package_count': '包裹数量',
        'weight': '重量',
        'shipper': '发件人',
        'consignee': '收件人',
        'origin': '始发地',
        'destination': '目的地'
    },
    'current_status': {
        'status_description': '当前状态描述',
        'location': '当前位置',
        'date': '日期',
        'time': '时间'
    },
    'delivery_info': {
        'scheduled_delivery': '预计送达时间',
        'delivery_option': '配送选项',
        'signature_required': '是否需要签名'
    },
    'tracking_history': [
        {
            'date': '日期',
            'time': '时间',
            'description': '状态描述',
            'location': '位置'
        }
    ]
}
```

查询失败时返回：
```python
{
    'success': False,
    'error': '错误信息',
    'tracking_number': '运单号'
}
```

## 🔧 API接口说明

### UPSTracker类

#### `__init__()`
初始化UPS查询器，设置请求头和会话。

#### `validate_tracking_number(tracking_number: str) -> bool`
验证UPS运单号格式是否有效。

**参数**:
- `tracking_number`: UPS运单号字符串

**返回**: 布尔值，True表示格式有效

#### `track_package(tracking_number: str) -> Dict`
查询UPS快递状态和详细信息。

**参数**:
- `tracking_number`: UPS运单号字符串

**返回**: 包含查询结果的字典

#### `format_result(result: Dict) -> str`
将查询结果格式化为可读的字符串。

**参数**:
- `result`: track_package方法返回的结果字典

**返回**: 格式化的字符串

## 📝 使用示例

### 基本查询
```python
from ups_tracker import UPSTracker

tracker = UPSTracker()
result = tracker.track_package("1Z999AA1234567890")

if result['success']:
    print("查询成功！")
    print(f"当前状态: {result['current_status']['status_description']}")
else:
    print(f"查询失败: {result['error']}")
```

### 批量查询
```python
tracking_numbers = [
    "1Z999AA1234567890",
    "1Z999AA0987654321"
]

for number in tracking_numbers:
    result = tracker.track_package(number)
    print(tracker.format_result(result))
    print("-" * 50)
```

### 验证运单号
```python
tracking_number = "1Z999AA1234567890"
if tracker.validate_tracking_number(tracking_number):
    result = tracker.track_package(tracking_number)
else:
    print("运单号格式无效")
```

## ⚠️ 注意事项

1. **网络连接**: 程序需要稳定的网络连接访问UPS官网
2. **请求频率**: 建议控制查询频率，避免过于频繁的请求
3. **运单号格式**: 确保输入的是有效的UPS运单号
4. **数据准确性**: 查询结果依赖于UPS官网数据的实时性和准确性
5. **异常处理**: 程序已包含完善的异常处理，但仍建议在生产环境中添加额外的错误处理逻辑

## 🔍 故障排除

### 常见问题

**1. 网络连接错误**
```
错误: 网络请求失败: XXX
解决: 检查网络连接，确保可以访问ups.com
```

**2. 运单号格式错误**
```
错误: 无效的UPS运单号格式
解决: 检查运单号格式，确保符合UPS规范
```

**3. 查询无结果**
```
错误: 未找到该运单号的信息
解决: 确认运单号正确，或稍后再试
```

**4. 响应解析错误**
```
错误: 响应解析失败
解决: 可能是UPS网站结构变化，需要更新程序
```

### 调试模式

如果需要查看详细的调试信息，可以在查询结果中查看`raw_data`字段：

```python
result = tracker.track_package("1Z999AA1234567890")
if 'raw_data' in result:
    import json
    print(json.dumps(result['raw_data'], indent=2))
```

## 📄 许可证

本项目仅供学习和个人使用。请遵守UPS网站的使用条款和服务协议。

## 🤝 贡献

欢迎提交Issues和Pull Requests来改进这个项目！

## 📞 联系方式

如有问题或建议，请提交Issue或联系开发者。

---

**免责声明**: 本程序仅用于技术学习和个人使用，不保证数据的准确性和完整性。请以UPS官方查询结果为准。