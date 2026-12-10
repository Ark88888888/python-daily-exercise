1. 这个脚本用来解析日志
2. 运行：python log_parser.py
"""parse_line解析一行;
extract_entities从消息里提取 ip / phone / email / amount;
summarize统计每个级别出现几次"""
3. 解析规则说明：日志格式是 `时间 | 级别 | 消息`，消息内部按 `key=value` 提取