import sys
import os
import time
import logging
from bypy import ByPy
from datetime import datetime
import PIL.ImageGrab
import pygetwindow as gw

app_name_cn= '微信'
app_name_en = 'WeChat'

def monitor_wechat():
    logging.debug("开始监控窗口")

    bp = ByPy()
    while True:
        try:
            active_window = gw.getActiveWindow()
            if active_window is None:
                logging.info("没有活动窗口,sleep 5s")
                time.sleep(5)
                continue
                
            title = active_window.title
            bbox = (active_window.left, active_window.top, active_window.left + active_window.width, active_window.top + active_window.height)
            
            if app_name_cn.lower() in title.lower() or app_name_en.lower() in title.lower():
                logging.info(f"检测到活动窗口: {title}")

                img = PIL.ImageGrab.grab(bbox)
                img.save('temp.jpg')
                current_time = datetime.now()
                formatted_time = current_time.strftime("%Y-%m-%d-%H-%M-%S")
                filename = f'{formatted_time}.jpg'
                upload_result = bp.upload('temp.jpg', filename)
                if upload_result:
                    logging.info(f"上传成功: {filename}")
                else:
                    logging.error(f"上传失败: {filename}")
            
            time.sleep(5)
        except Exception as e:
            logging.error(f"错误: {e}")
            time.sleep(10)

def main():
    # 配置日志
    log_dir = os.path.dirname(os.path.abspath(__file__))
    log_filename = datetime.now().strftime("%Y-%m-%d-%H-%M-%S") + ".log"
    log_filepath = os.path.join(log_dir, log_filename)
    
    # 创建文件处理器，设置为无缓冲模式
    file_handler = logging.FileHandler(log_filepath, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    
    # 创建控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    
    # 设置日志格式
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # 配置根日志记录器
    logging.basicConfig(
        level=logging.INFO,
        handlers=[file_handler, console_handler],
        force=True  # 强制重新配置
    )
    
    # 确保日志立即写入文件
    logging.getLogger().handlers[0].flush()
    
    logging.debug("程序开始运行")
    monitor_wechat()

if __name__ == "__main__":
    main()