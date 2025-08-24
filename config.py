
# API密钥池
API_KEYS = [
    "AIzaSyC7R8BsVwHwuYX-ohzmGae-ABPl2tY8cjY",
    # 可以添加更多密钥
]

# 当前使用的密钥索引
_current_key_index = 0

def get_next_api_key():
    """
    按顺序获取下一个API密钥
    """
    global _current_key_index
    key = API_KEYS[_current_key_index]
    _current_key_index = (_current_key_index + 1) % len(API_KEYS)
    return key
MODEL_NAME = "gemini-2.5-flash"
HTTP_PROXY="http://127.0.0.1:7897"
HTTPS_PROXY="http://127.0.0.1:7897"
HOTKEY="ctrl+alt+a"


