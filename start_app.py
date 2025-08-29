# -*- coding: utf-8 -*-
"""
Created on Fri Aug 29 14:10:46 2025

@author: Haiyang
"""


# start_app.py
import sys
import os
import webbrowser
import streamlit.web.cli as stcli

if __name__ == "__main__":
    # 自动打开浏览器
    webbrowser.open("http://localhost:8501")

    # riceKcAPP.py 的绝对路径
    script_path = os.path.join(os.path.dirname(__file__), "riceKcAPP.py")

    # 调用 Streamlit 运行 app
    sys.argv = ["streamlit", "run", script_path, "--server.port=8501", "--server.headless=true"]
    sys.exit(stcli.main())

