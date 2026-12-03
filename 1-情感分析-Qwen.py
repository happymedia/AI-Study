#!/usr/bin/env python3.15
# coding: utf-8

# In[1]:


import json
import os
import dashscope
from dashscope.api_entities.dashscope_response import Role

# 从环境变量中，获取 DASHSCOPE_API_KEY
api_key = os.environ.get('DASHSCOPE_API_KEY')
dashscope.api_key = api_key

# 封装模型响应函数
def get_response(messages):
    response = dashscope.Generation.call(
        model='qwen-plus',
        messages=messages,
        result_format='message'  # 将输出设置为message形式
    )
    return response

review = '这款音效特别好 给你意想不到的音质。'
messages=[
   {"role": "system", "content": "你是一名舆情分析师，帮我判断产品口碑的正负向，回复请用一个词语：正向 或者 负向"},
   {"role": "user", "content": review}
 ]

# review = '帮我写一个算法，实现一个二分查找算法'
# messages=[
#     {"role": "system", "content": "你是一名软件开发工程师，帮我写一段代码用 Markdown 格式输出，不要有任何其他内容，直接输出代码"},
#     {"role": "user", "content": review}
#   ]

response = get_response(messages)
if response.status_code == 200:
    print(response.output.choices[0].message.content)
else:
    print(f"请求失败：{response.code} {response.message}")

