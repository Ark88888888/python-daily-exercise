import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)s | %(message)s',
    filename='app.log',
    filemode='a',
    encoding='utf-8',
)

logging.debug('这是调试信息')
logging.info('这是正常信息')
logging.warning('这是警告')
logging.error('这是错误')
